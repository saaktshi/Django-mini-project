from django.contrib import admin
from .models import Category, Dish


@admin.register(Dish)
class DishAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'is_veg', 'added_by')
    list_filter = ('category', 'is_veg')
    search_fields = ('name', 'description')


admin.site.register(Category)
