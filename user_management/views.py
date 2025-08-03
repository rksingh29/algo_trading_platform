from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse


@login_required
def user_dashboard(request):
    """User dashboard with overview of strategies, trades, and P&L"""
    return render(request, 'user_management/dashboard.html')


@login_required
def user_profile(request):
    """User profile management"""
    return render(request, 'user_management/profile.html')


@login_required
def user_settings(request):
    """User settings and preferences"""
    return render(request, 'user_management/settings.html') 