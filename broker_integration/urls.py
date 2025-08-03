from django.urls import path
from . import views

app_name = 'broker_integration'

urlpatterns = [
    path('accounts/', views.broker_accounts, name='broker_accounts'),
    path('accounts/add/', views.add_broker_account, name='add_broker_account'),
    path('config/', views.broker_config, name='broker_config'),
] 