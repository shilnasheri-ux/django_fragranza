from django.contrib import admin
from .models import Signup, CartItem, Order

admin.site.register(Signup)
admin.site.register(CartItem)
admin.site.register(Order)