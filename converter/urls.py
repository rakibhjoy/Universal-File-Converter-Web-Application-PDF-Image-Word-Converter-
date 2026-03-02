"""
URL patterns for the converter app.
"""
from django.urls import path
from . import views

app_name = 'converter'

urlpatterns = [
    # Pages
    path('', views.home, name='home'),
    path('convert/<str:conversion_type>/', views.convert_page, name='convert_page'),
    path('features/', views.features, name='features'),
    path('about/', views.about, name='about'),

    # API endpoints
    path('api/convert/', views.api_convert, name='api_convert'),
    path('api/status/<uuid:task_id>/', views.api_status, name='api_status'),
    path('api/download/<uuid:task_id>/', views.api_download, name='api_download'),
    path('api/batch-convert/', views.api_batch_convert, name='api_batch_convert'),
]
