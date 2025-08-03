"""
WSGI config for algo_trading_platform project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'algo_trading_platform.settings')

application = get_wsgi_application() 