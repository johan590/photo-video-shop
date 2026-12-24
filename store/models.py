from django.contrib.auth.models import User
from django.db import models

class Category(models.Model):
    name = models.CharField("Название", max_length=80)
    slug = models.SlugField("Адрес (латиницей)", unique=True)
    image = models.ImageField("Картинка", upload_to="categories/", blank=True)
    def __str__(self): return self.name

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="products", verbose_name="Категория")
    name = models.CharField("Название", max_length=150)
    description = models.TextField("Описание")
    specs = models.TextField("Характеристики (по одной на строку)", blank=True)
    price = models.PositiveIntegerField("Цена, ₽")
    stock = models.PositiveIntegerField("Остаток", default=0)
    image = models.ImageField("Фото", upload_to="products/", blank=True)
    def __str__(self): return self.name

class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="gallery")
    image = models.ImageField(upload_to="gallery/")

class CartItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="cart")
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    class Meta: unique_together = ("user", "product")
    def total(self): return self.product.price * self.quantity

class Order(models.Model):
    STATUSES = [("new", "Новый"), ("work", "В обработке"), ("done", "Выполнен")]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="orders")
    created = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=STATUSES, default="new")
    total = models.PositiveIntegerField(default=0)
    address = models.CharField("Адрес доставки", max_length=250)

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True)
    name = models.CharField(max_length=150)
    price = models.PositiveIntegerField()
    quantity = models.PositiveIntegerField()

class Review(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="reviews")
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField("Оценка", choices=[(i, i) for i in range(5, 0, -1)])
    text = models.TextField("Отзыв")
    created = models.DateTimeField(auto_now_add=True)
