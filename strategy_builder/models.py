from django.db import models
from django.contrib.auth.models import User
from web_scanner.models import Stock


class Indicator(models.Model):
    """Model to store technical indicators"""
    INDICATOR_TYPES = [
        ('RSI', 'Relative Strength Index'),
        ('MACD', 'Moving Average Convergence Divergence'),
        ('SUPERTREND', 'SuperTrend'),
        ('BOLLINGER', 'Bollinger Bands'),
        ('STOCHASTIC', 'Stochastic Oscillator'),
        ('MA', 'Moving Average'),
    ]
    
    name = models.CharField(max_length=50, choices=INDICATOR_TYPES)
    description = models.TextField(blank=True)
    parameters = models.JSONField(default=dict)  # Store indicator parameters
    
    def __str__(self):
        return self.name


class Strategy(models.Model):
    """Model to store trading strategies"""
    STRATEGY_TYPES = [
        ('SCALPING', 'Scalping'),
        ('SWING', 'Swing Trading'),
        ('POSITIONAL', 'Positional Trading'),
        ('DAY', 'Day Trading'),
    ]
    
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    strategy_type = models.CharField(max_length=20, choices=STRATEGY_TYPES)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.name} - {self.user.username}"


class StrategyCondition(models.Model):
    """Model to store strategy conditions"""
    CONDITION_TYPES = [
        ('ENTRY', 'Entry Condition'),
        ('EXIT', 'Exit Condition'),
    ]
    
    OPERATORS = [
        ('AND', 'AND'),
        ('OR', 'OR'),
        ('NOT', 'NOT'),
    ]
    
    strategy = models.ForeignKey(Strategy, on_delete=models.CASCADE, related_name='conditions')
    condition_type = models.CharField(max_length=10, choices=CONDITION_TYPES)
    indicator = models.ForeignKey(Indicator, on_delete=models.CASCADE)
    operator = models.CharField(max_length=3, choices=OPERATORS, default='AND')
    value = models.FloatField()
    comparison = models.CharField(max_length=10, default='>')  # >, <, >=, <=, ==
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return f"{self.strategy.name} - {self.condition_type} - {self.indicator.name}"


class UserStrategyMap(models.Model):
    """Model to map users to their strategies"""
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    strategy = models.ForeignKey(Strategy, on_delete=models.CASCADE)
    is_favorite = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['user', 'strategy']
    
    def __str__(self):
        return f"{self.user.username} - {self.strategy.name}" 