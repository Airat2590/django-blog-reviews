from django.contrib import admin
from .models import Review

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('fio', 'email', 'is_checked', 'created_at')
    list_editable = ('is_checked',)
    list_filter = ('is_checked',)