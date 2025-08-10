from django.contrib import admin
from .models import Blog


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'status', 'views', 'like_count', 'created_at']
    list_filter = ['status', 'created_at', 'author']
    search_fields = ['title', 'content', 'author__username']
    readonly_fields = ['id', 'slug', 'views', 'like_count', 'read_time', 'created_at', 'updated_at']
    prepopulated_fields = {'slug': ('title',)}
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'content', 'excerpt', 'image')
        }),
        ('Metadata', {
            'fields': ('author', 'tags', 'status')
        }),
        ('Statistics', {
            'fields': ('views', 'like_count', 'read_time'),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at', 'published_at'),
            'classes': ('collapse',)
        }),
    ) 