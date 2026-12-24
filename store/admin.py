from django.contrib import admin
from .models import *
for m in (Category, Product, ProductImage, CartItem, Order, OrderItem, Review):
    admin.site.register(m)
