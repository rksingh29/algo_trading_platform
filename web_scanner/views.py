from django.shortcuts import render
from django.http import JsonResponse
from .models import ScannedResult, Stock


def scanner_dashboard(request):
    """Main scanner dashboard view"""
    # Get recent scan results
    recent_results = ScannedResult.objects.select_related('stock').order_by('-timestamp')[:50]
    
    # Get available stocks
    stocks = Stock.objects.filter(is_active=True).order_by('symbol')
    
    context = {
        'recent_results': recent_results,
        'stocks': stocks,
    }
    return render(request, 'web_scanner/scanner_dashboard.html', context)


def scan_results_api(request):
    """API endpoint to get scan results"""
    results = ScannedResult.objects.select_related('stock').order_by('-timestamp')[:100]
    
    data = []
    for result in results:
        data.append({
            'stock': result.stock.symbol,
            'signal': result.signal,
            'price': float(result.price),
            'rsi': result.rsi,
            'supertrend': result.supertrend,
            'volume': result.volume,
            'timestamp': result.timestamp.strftime("%Y-%m-%d %H:%M:%S")
        })
    
    return JsonResponse({'results': data}) 