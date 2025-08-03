from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import Order, LivePosition, StrategyExecutionConfig


@login_required
def dashboard(request):
    """Trade execution dashboard"""
    orders = Order.objects.filter(user=request.user).order_by('-created_at')[:10]
    positions = LivePosition.objects.filter(user=request.user)
    return render(request, 'trade_execution/dashboard.html', {
        'orders': orders,
        'positions': positions
    })


@login_required
def order_list(request):
    """List all orders for the current user"""
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'trade_execution/order_list.html', {
        'orders': orders
    })


@login_required
def position_list(request):
    """List all positions for the current user"""
    positions = LivePosition.objects.filter(user=request.user)
    return render(request, 'trade_execution/position_list.html', {
        'positions': positions
    })


@login_required
def place_order(request):
    """Place a new order"""
    if request.method == 'POST':
        # Handle order placement
        pass
    return render(request, 'trade_execution/place_order.html') 