from django.contrib import admin

from apps.catalog.models import Category, Brand, Tag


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