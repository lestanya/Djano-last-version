from django.contrib import admin
from .models import PizzaModel, CartItem, Reviews, Customer


admin.site.register(PizzaModel)
admin.site.register(CartItem)
admin.site.register(Reviews)
admin.site.register(Customer)