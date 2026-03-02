from django.contrib import admin
from .models import ConversionTask


@admin.register(ConversionTask)
class ConversionTaskAdmin(admin.ModelAdmin):
    list_display = ['id', 'original_filename', 'conversion_type', 'status', 'created_at']
    list_filter = ['status', 'conversion_type', 'created_at']
    search_fields = ['original_filename', 'id']
    readonly_fields = ['id', 'created_at', 'completed_at']
