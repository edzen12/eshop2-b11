from django.contrib import admin

from apps.catalog.models import (
    Category, Brand, Tag, 
    Product, ProductVariant, ProductImage
)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'parent', 'slug', 'is_active', 'created_at')
    list_display_links = ('id', 'name')
    list_editable = ('is_active',)
    list_filter = ('is_active', 'parent', 'created_at')
    search_fields = ('name', 'slug')
    prepopulated_fields = {"slug":("name",)}
    autocomplete_fields = ('parent',)
    list_select_related = ('parent',)
    readonly_fields = ('created_at', 'updated_at')
    list_per_page = 25


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'slug', 'website', 'is_active')
    list_display_links = ('id', 'name')
    list_editable = ('is_active',)
    search_fields = ('name','slug')
    list_filter = ('is_active',)
    prepopulated_fields = {'slug':('name',)}
    list_per_page = 25


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'slug')
    list_display_links = ('id', 'name')
    search_fields = ('name', 'slug')
    prepopulated_fields = {'slug':('name',)} 
    list_per_page = 25 



class ProductVariantInline(admin.TabularInline):
    model = ProductVariant
    extra = 1
    fields = ('name', 'sku', 'price', 'old_price', 'stock', 'is_active')


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1
    fields = ('image', 'alt_text', 'sort_order')


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'name', 'category', 'brand', 'status', 
        'in_stock', 'is_featured', 'created_at'
    )
    list_display_links = ("id", "name")
    list_editable = ("status", "is_featured")
    list_filter = (
        "status", "category", "brand",
        "tags", "is_featured", "created_at",
    )
    search_fields = ("name", "slug", "variants__sku")
    prepopulated_fields = {"slug": ("name",)}
    autocomplete_fields = ("category", "brand", "tags",)
    list_select_related = ("category","brand")
    readonly_fields = ("created_at", "updated_at")
    inlines = [
        ProductVariantInline,
        ProductImageInline,
    ]
    fieldsets = (
        ("Основная информация",
            {"fields": ("name", "slug", "category", "brand", "tags",)}
        ),
        ("Описание",
            {"fields": ("short_description", "description", "warranty_months")}
        ),
        ("Публикация",
            {"fields": ("status", "is_featured")}
        ),
        ("Даты",
            {"fields": ("created_at", "updated_at",), "classes": ("collapse",)}
        ),
    )
    list_per_page = 25

    @admin.display(description="В наличии", boolean=True)
    def in_stock(self, obj):
        return obj.is_in_stock



@admin.register(ProductVariant)
class ProductVariantAdmin(admin.ModelAdmin):
    list_display = (
        "sku", "product", "name", "price",
        "old_price", "stock", "is_active"
    )
    list_display_links = ("sku",)
    list_editable = ("price", "old_price", "stock", "is_active")
    list_filter = ("is_active", "product__category", "product__brand")
    search_fields = ("sku", "name", "product__name")
    autocomplete_fields = ("product",)
    list_select_related = ("product",)
    readonly_fields = ("created_at", "updated_at")
    list_per_page = 25