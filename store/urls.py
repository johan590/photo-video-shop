from django.contrib.auth import views as auth
from django.urls import path
from . import views as v
login_view = auth.LoginView.as_view(template_name="store/form.html", extra_context={"title": "Вход", "button": "Войти", "link": "register", "link_text": "Нет аккаунта? Зарегистрироваться"})
urlpatterns = [
    path("", v.home, name="home"),
    path("catalog/", v.catalog, name="catalog"),
    path("product/<int:pk>/", v.product, name="product"),
    path("register/", v.register, name="register"),
    path("login/", login_view, name="login"),
    path("logout/", auth.LogoutView.as_view(), name="logout"),
    path("profile/", v.profile, name="profile"),
    path("cart/", v.cart, name="cart"),
    path("cart/add/<int:pk>/", v.cart_add, name="cart_add"),
    path("cart/update/<int:pk>/", v.cart_update, name="cart_update"),
    path("panel/", v.panel, name="panel"),
    path("panel/<str:kind>/add/", v.edit, name="add"),
    path("panel/<str:kind>/<int:pk>/", v.edit, name="edit"),
    path("panel/<str:kind>/<int:pk>/delete/", v.delete, name="delete"),
    path("panel/order/<int:pk>/status/", v.order_status, name="order_status"),
]
