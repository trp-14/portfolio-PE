from django.contrib import admin
from .models import Category, Product, LiveEvent, Cart, CartItem


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display  = ['name', 'slug', 'icon', 'order']
    list_editable = ['order']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display   = ['name', 'category', 'price', 'live_price', 'stock', 'is_active', 'is_featured', 'order']
    list_editable  = ['price', 'live_price', 'stock', 'is_active', 'is_featured', 'order']
    list_filter    = ['is_active', 'is_featured', 'category']
    search_fields  = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(LiveEvent)
class LiveEventAdmin(admin.ModelAdmin):
    list_display  = ['title', 'starts_at', 'is_active', 'viewer_count']
    list_editable = ['is_active', 'viewer_count']
    filter_horizontal = ['products']


class CartItemInline(admin.TabularInline):
    model  = CartItem
    extra  = 0
    fields = ['product', 'quantity', 'unit_price', 'subtotal']
    readonly_fields = ['subtotal']


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ['session_key', 'item_count', 'total', 'created_at']
    readonly_fields = ['session_key', 'created_at', 'updated_at']
    inlines = [CartItemInline]

    def has_add_permission(self, request):
        return False
