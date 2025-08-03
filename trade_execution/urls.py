from django.urls import path
from . import views

app_name = 'trade_execution'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('orders/', views.order_list, name='order_list'),
    path('positions/', views.position_list, name='position_list'),
    path('place-order/', views.place_order, name='place_order'),
] 