# -*- coding: utf-8 -*-
from django.contrib import admin
from .models import Article, ArticleImage, Category


class CategoryAdmin(admin.ModelAdmin):
    list_display = ('category', 'slug')
    prepopulated_fields = {'slug': ('category',)}
    fieldsets = (
        ('', {
            'fields': ('category', 'slug'),
        }),
    )


class ArticleImageInline(admin.TabularInline):
    model = ArticleImage
    extra = 0
    fieldsets = (
        ('', {
            'fields': ('title', 'image',),
        }),
    )


class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'pub_date', 'slug', 'main_page')
    inlines = [ArticleImageInline]
    multiupload_form = True
    multiupload_list = False
    prepopulated_fields = {'slug': ('title',)}
    raw_id_fields = ('category',)
    fieldsets = (
        ('', {
            'fields': ('pub_date', 'title', 'description', 'main_page', 'category'),
        }),
        ((u'Додатково'), {
            'classes': ('grp-collapse grp-closed',),
            'fields': ('slug',),
        }),
    )


admin.site.register(Category, CategoryAdmin)
admin.site.register(Article, ArticleAdmin)