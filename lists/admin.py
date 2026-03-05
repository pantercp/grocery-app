from django.contrib import admin
from .models import GroceryList, GroceryItem

@admin.register(GroceryList)
class GroceryListAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_by', 'created_at']
    # REMOVED filter_horizontal - not ManyToMany

@admin.register(GroceryItem)
class GroceryItemAdmin(admin.ModelAdmin):
    list_display = ['name', 'grocery_list', 'quantity', 'is_done', 'added_by']
    list_filter = ['is_done', 'grocery_list', 'added_by']
