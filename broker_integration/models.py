from django.db import models
from django.contrib.auth.models import User


class BrokerAccount(models.Model):
    """Model to store broker account information"""
    BROKER_CHOICES = [
        ('DHAN', 'Dhan'),
        ('ZERODHA', 'Zerodha Kite Connect'),
        ('ANGEL', 'Angel One'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    broker_name = models.CharField(max_length=20, choices=BROKER_CHOICES)
    account_id = models.CharField(max_length=50)
    api_key = models.CharField(max_length=100)
    api_secret = models.CharField(max_length=100)
    access_token = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['user', 'broker_name', 'account_id']
    
    def __str__(self):
        return f"{self.user.username} - {self.broker_name}"


class BrokerConfig(models.Model):
    """Model to store broker-specific configuration"""
    broker_name = models.CharField(max_length=20, choices=BrokerAccount.BROKER_CHOICES)
    config_key = models.CharField(max_length=100)
    config_value = models.TextField()
    description = models.TextField(blank=True)
    
    class Meta:
        unique_together = ['broker_name', 'config_key']
    
    def __str__(self):
        return f"{self.broker_name} - {self.config_key}"


class UserBrokerMap(models.Model):
    """Model to map users to their preferred broker accounts"""
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    default_broker_account = models.ForeignKey(BrokerAccount, on_delete=models.SET_NULL, null=True, blank=True)
    demo_mode = models.BooleanField(default=True)  # Default to demo mode for safety
    
    def __str__(self):
        return f"{self.user.username} - {'Demo' if self.demo_mode else 'Live'} Mode" 