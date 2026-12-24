from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db import transaction
from django.db.models import ProtectedError
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from .forms import *
from .models import *

staff_only = user_passes_test(lambda u: u.is_staff)

def home(request):
    return render(request, "store/home.html", {"products": Product.objects.order_by("-id")[:4], "categories": Category.objects.all()})

def catalog(request):
    items, form = Product.objects.all(), FilterForm(request.GET)
    form.is_valid()
    d = form.cleaned_data
    # поиск без учёта регистра, в том числе для кириллицы (SQLite сам этого не умеет)
    if d.get("q"):
        q = d["q"].casefold()
        items = items.filter(id__in=[p.id for p in Product.objects.all() if q in p.name.casefold()])
    if d.get("category"): items = items.filter(category__slug=d["category"])
    if d.get("min") is not None: items = items.filter(price__gte=d["min"])
    if d.get("max") is not None: items = items.filter(price__lte=d["max"])
    if d.get("stock"): items = items.filter(stock__gt=0)
    items = items.order_by({"cheap": "price", "expensive": "-price"}.get(d.get("sort"), "-id"))
    return render(request, "store/catalog.html", {"products": items, "categories": Category.objects.all()})

def product(request, pk):
    item = get_object_or_404(Product, pk=pk)
    form = ReviewForm(request.POST or None)
    if request.method == "POST" and request.user.is_authenticated and form.is_valid():
        form.instance.product, form.instance.user = item, request.user
        form.save()
        return redirect("product", pk)
    return render(request, "store/product.html", {"p": item, "form": form})

def register(request):
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        login(request, form.save())
        return redirect("profile")
    return render(request, "store/form.html", {"form": form, "title": "Регистрация", "button": "Создать аккаунт", "link": "login", "link_text": "Уже есть аккаунт? Войти"})

@login_required
def profile(request):
    form = ProfileForm(request.POST or None, instance=request.user)
    if form.is_valid():
        form.save()
        messages.success(request, "Данные сохранены")
        return redirect("profile")
    return render(request, "store/profile.html", {"form": form, "orders": request.user.orders.order_by("-created")})

@login_required
def cart(request):
    items = request.user.cart.select_related("product")
    form = OrderForm(request.POST or None)
    if form.is_valid() and items:
        with transaction.atomic():
            short = [i.product.name for i in items if i.quantity > i.product.stock]
            if short:
                messages.error(request, "Недостаточно на складе: " + ", ".join(short))
                return redirect("cart")
            order = form.save(commit=False)
            order.user, order.total = request.user, sum(i.total() for i in items)
            order.save()
            for i in items:
                OrderItem.objects.create(order=order, product=i.product, name=i.product.name, price=i.product.price, quantity=i.quantity)
                i.product.stock -= i.quantity
                i.product.save()
            items.delete()
        messages.success(request, "Заказ оформлен")
        return redirect("profile")
    return render(request, "store/cart.html", {"items": items, "form": form, "total": sum(i.total() for i in items)})

@login_required
@require_POST
def cart_add(request, pk):
    p = get_object_or_404(Product, pk=pk, stock__gt=0)
    item, new = CartItem.objects.get_or_create(user=request.user, product=p)
    if not new and item.quantity < p.stock:
        item.quantity += 1
        item.save()
    return redirect("cart")

@login_required
@require_POST
def cart_update(request, pk):
    item = get_object_or_404(CartItem, pk=pk, user=request.user)
    try: qty = int(request.POST.get("quantity", 1))
    except ValueError: qty = 1
    if "delete" in request.POST or qty < 1: item.delete()
    else:
        item.quantity = min(qty, max(item.product.stock, 1))
        item.save()
    return redirect("cart")

@staff_only
def panel(request):
    return render(request, "store/panel.html", {"products": Product.objects.all(), "categories": Category.objects.all(), "orders": Order.objects.order_by("-created"), "statuses": Order.STATUSES})

KINDS = {"product": (Product, ProductForm), "category": (Category, CategoryForm)}

@staff_only
def edit(request, kind, pk=None):
    if kind not in KINDS: return redirect("panel")
    model, form_class = KINDS[kind]
    obj = get_object_or_404(model, pk=pk) if pk else None
    form = form_class(request.POST or None, request.FILES or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect("panel")
    return render(request, "store/form.html", {"form": form, "title": "Редактирование" if pk else "Добавление", "button": "Сохранить", "link": "panel", "link_text": "Назад в панель"})

@staff_only
@require_POST
def delete(request, kind, pk):
    if kind in KINDS:
        try: get_object_or_404(KINDS[kind][0], pk=pk).delete()
        except ProtectedError: messages.error(request, "Сначала удалите товары этой категории")
    return redirect("panel")

@staff_only
@require_POST
def order_status(request, pk):
    status = request.POST.get("status")
    if status in dict(Order.STATUSES): Order.objects.filter(pk=pk).update(status=status)
    return redirect("panel")
