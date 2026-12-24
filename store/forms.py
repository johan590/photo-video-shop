from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Category, Product, Review, Order

class RegisterForm(UserCreationForm):
    first_name = forms.CharField(label="Имя")
    email = forms.EmailField(label="Email")
    agree = forms.BooleanField(label="Согласен с правилами магазина")
    class Meta:
        model = User
        fields = ("first_name", "username", "email")

class ProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ("first_name", "last_name", "email")

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = "__all__"

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = "__all__"

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ("rating", "text")

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ("address",)

class FilterForm(forms.Form):
    q = forms.CharField(required=False)
    category = forms.SlugField(required=False)
    min = forms.IntegerField(required=False, min_value=0)
    max = forms.IntegerField(required=False, min_value=0)
    stock = forms.BooleanField(required=False)
    sort = forms.CharField(required=False)
