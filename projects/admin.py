from django.contrib import admin
from .models import Project

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'status', 'completion_date', 'created_at']
    list_filter = ['status', 'completion_date']
    search_fields = ['title', 'description', 'technologies']
    readonly_fields = ['created_at', 'updated_at']
    ordering = ['-completion_date']
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'image', 'description', 'status')
        }),
        ('Дополнительная информация', {
            'fields': ('technologies', 'completion_date', 'project_url')
        }),
        ('Системные поля', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)  
        }),
    )