"""
Admin configuration for experiences app.
"""
from django.contrib import admin
from .models import InterviewExperience

@admin.register(InterviewExperience)
class InterviewExperienceAdmin(admin.ModelAdmin):
    list_display = ('company_name', 'role', 'user', 'difficulty', 'result', 'interview_date', 'created_at')
    list_filter = ('difficulty', 'result', 'created_at')
    search_fields = ('company_name', 'role', 'user__username')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('User & Company Info', {
            'fields': ('user', 'company_name', 'role')
        }),
        ('Interview Details', {
            'fields': ('interview_date', 'difficulty', 'rounds', 'questions', 'tips', 'result')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def save_model(self, request, obj, form, change):
        if not change:
            obj.user = request.user
        super().save_model(request, obj, form, change)
