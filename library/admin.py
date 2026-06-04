from django.contrib import admin
from .models import Category, Book, Member


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'category', 'stock', 'is_available']
    list_filter = ['category', 'is_available']
    search_fields = ['title', 'author']


@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone', 'joined_date', 'is_active']
    list_filter = ['is_active']
    search_fields = ['name', 'email']