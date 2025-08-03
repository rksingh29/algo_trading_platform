"""
URL configuration for algo_trading_platform project.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('web_scanner.urls')),
    path('strategy/', include('strategy_builder.urls')),
    path('trade/', include('trade_execution.urls')),
    path('user/', include('user_management.urls')),
    path('broker/', include('broker_integration.urls')),
] 