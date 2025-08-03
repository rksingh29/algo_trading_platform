from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import BrokerAccount, BrokerConfig, UserBrokerMap


@login_required
def broker_accounts(request):
    """List broker accounts for the current user"""
    accounts = BrokerAccount.objects.filter(user=request.user)
    return render(request, 'broker_integration/accounts.html', {
        'accounts': accounts
    })


@login_required
def add_broker_account(request):
    """Add a new broker account"""
    if request.method == 'POST':
        # Handle broker account creation
        pass
    return render(request, 'broker_integration/add_account.html')


@login_required
def broker_config(request):
    """Broker configuration settings"""
    configs = BrokerConfig.objects.all()
    return render(request, 'broker_integration/config.html', {
        'configs': configs
    }) 