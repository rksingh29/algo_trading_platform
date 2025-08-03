from django.urls import path
from . import views

app_name = 'strategy_builder'

urlpatterns = [
    path('', views.strategy_list, name='strategy_list'),
    path('create/', views.create_strategy, name='create_strategy'),
    path('<int:strategy_id>/', views.strategy_detail, name='strategy_detail'),
    path('<int:strategy_id>/edit/', views.edit_strategy, name='edit_strategy'),
] 