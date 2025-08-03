from django.urls import path
from . import views

app_name = 'user_management'

urlpatterns = [
    path('dashboard/', views.user_dashboard, name='user_dashboard'),
    path('profile/', views.user_profile, name='user_profile'),
    path('settings/', views.user_settings, name='user_settings'),
] 