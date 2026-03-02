"""
Models for tracking file conversions.
"""
import uuid
from django.db import models
from django.utils import timezone


class ConversionTask(models.Model):
    """Track each file conversion task."""
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    original_filename = models.CharField(max_length=255)
    original_format = models.CharField(max_length=20)
    target_format = models.CharField(max_length=20)
    conversion_type = models.CharField(max_length=50)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    input_file = models.FileField(upload_to='uploads/%Y/%m/%d/')
    output_file = models.FileField(upload_to='conversions/%Y/%m/%d/', null=True, blank=True)
    file_size = models.BigIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    error_message = models.TextField(blank=True, default='')
    ip_address = models.GenericIPAddressField(null=True, blank=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Conversion Task'
        verbose_name_plural = 'Conversion Tasks'

    def __str__(self):
        return f"{self.original_filename} → {self.target_format} ({self.status})"

    @property
    def is_expired(self):
        """Check if file has expired (30 min)."""
        from django.conf import settings
        if self.completed_at:
            return (timezone.now() - self.completed_at).total_seconds() > settings.FILE_EXPIRY_TIME
        return (timezone.now() - self.created_at).total_seconds() > settings.FILE_EXPIRY_TIME * 2
