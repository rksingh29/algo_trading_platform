from django.urls import path
from . import views

app_name = 'web_scanner'

urlpatterns = [
    path('', views.scanner_dashboard, name='scanner_dashboard'),
    path('api/results/', views.scan_results_api, name='scan_results_api'),
] 