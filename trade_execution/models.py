from django.db import models
from django.contrib.auth.models import User
from web_scanner.models import Stock
from strategy_builder.models import Strategy
from broker_integration.models import BrokerAccount


class Order(models.Model):
    """Model to store order information"""
    ORDER_TYPES = [
        ('MARKET', 'Market Order'),
        ('LIMIT', 'Limit Order'),
        ('STOP', 'Stop Order'),
        ('STOP_LIMIT', 'Stop Limit Order'),
    ]
    
    SIDES = [
        ('BUY', 'Buy'),
        ('SELL', 'Sell'),
    ]
    
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('EXECUTED', 'Executed'),
        ('CANCELLED', 'Cancelled'),
        ('REJECTED', 'Rejected'),
        ('PARTIAL', 'Partially Executed'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    strategy = models.ForeignKey(Strategy, on_delete=models.CASCADE, null=True, blank=True)
    broker_account = models.ForeignKey(BrokerAccount, on_delete=models.CASCADE)
    stock = models.ForeignKey(Stock, on_delete=models.CASCADE)
    order_type = models.CharField(max_length=20, choices=ORDER_TYPES)
    side = models.CharField(max_length=4, choices=SIDES)
    quantity = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    stop_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    broker_order_id = models.CharField(max_length=100, blank=True)
    executed_quantity = models.IntegerField(default=0)
    average_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.stock.symbol} - {self.side} - {self.quantity}"


class ExecutionLog(models.Model):
    """Model to store execution logs"""
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='execution_logs')
    action = models.CharField(max_length=50)  # PLACE, MODIFY, CANCEL, EXECUTE
    details = models.JSONField(default=dict)
    timestamp = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.order} - {self.action} - {self.timestamp}"


class LivePosition(models.Model):
    """Model to store live positions"""
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    stock = models.ForeignKey(Stock, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    average_price = models.DecimalField(max_digits=10, decimal_places=2)
    current_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    unrealized_pnl = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    realized_pnl = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['user', 'stock']
    
    def __str__(self):
        return f"{self.user.username} - {self.stock.symbol} - {self.quantity}"


class StrategyExecutionConfig(models.Model):
    """Model to store strategy execution configuration"""
    strategy = models.OneToOneField(Strategy, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=False)
    demo_mode = models.BooleanField(default=True)
    max_position_size = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    stop_loss_percentage = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    take_profit_percentage = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    max_daily_trades = models.IntegerField(null=True, blank=True)
    max_daily_loss = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.strategy.name} - {'Demo' if self.demo_mode else 'Live'}" 