from django.contrib import admin
from .models import Article, Author, Category, Tag


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'category', 'pub_date', 'short_content']
    list_filter = ['category', 'author', 'pub_date']
    search_fields = ['title', 'content']
    filter_horizontal = ['tags']

    def short_content(self, obj):
        return obj.content[:50] + '...'

    short_content.short_description = 'Краткое содержание'


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name']


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name']
