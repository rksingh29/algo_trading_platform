from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import Strategy, StrategyCondition, Indicator


@login_required
def strategy_list(request):
    """List all strategies for the current user"""
    strategies = Strategy.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'strategy_builder/strategy_list.html', {
        'strategies': strategies
    })


@login_required
def create_strategy(request):
    """Create a new strategy"""
    if request.method == 'POST':
        # Handle strategy creation
        pass
    return render(request, 'strategy_builder/create_strategy.html')


@login_required
def strategy_detail(request, strategy_id):
    """View strategy details"""
    strategy = get_object_or_404(Strategy, id=strategy_id, user=request.user)
    return render(request, 'strategy_builder/strategy_detail.html', {
        'strategy': strategy
    })


@login_required
def edit_strategy(request, strategy_id):
    """Edit an existing strategy"""
    strategy = get_object_or_404(Strategy, id=strategy_id, user=request.user)
    if request.method == 'POST':
        # Handle strategy editing
        pass
    return render(request, 'strategy_builder/edit_strategy.html', {
        'strategy': strategy
    }) 