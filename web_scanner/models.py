from django.db import models
from django.contrib.auth.models import User


class Stock(models.Model):
    """Stock model to store stock information"""
    symbol = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    exchange = models.CharField(max_length=10, default='NSE')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.symbol} - {self.name}"

    class Meta:
        ordering = ['symbol']


class IndicatorSignal(models.Model):
    """Model to store technical indicator signals"""
    SIGNAL_TYPES = [
        ('BUY', 'Buy Signal'),
        ('SELL', 'Sell Signal'),
        ('HOLD', 'Hold Signal'),
    ]
    
    name = models.CharField(max_length=50)  # RSI, MACD, SuperTrend, etc.
    signal_type = models.CharField(max_length=4, choices=SIGNAL_TYPES)
    value = models.FloatField()
    threshold = models.FloatField(null=True, blank=True)
    description = models.TextField(blank=True)
    
    def __str__(self):
        return f"{self.name} - {self.signal_type}"


class ScannedResult(models.Model):
    """Model to store scan results"""
    stock = models.ForeignKey(Stock, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    volume = models.BigIntegerField()
    rsi = models.FloatField(null=True, blank=True)
    supertrend = models.CharField(max_length=10, null=True, blank=True)
    signal = models.CharField(max_length=10, default='HOLD')
    timestamp = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-timestamp']
        indexes = [
            models.Index(fields=['stock', '-timestamp']),
            models.Index(fields=['signal', '-timestamp']),
        ]
    
    def __str__(self):
        return f"{self.stock.symbol} - {self.signal} at {self.price}" 