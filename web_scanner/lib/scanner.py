import random
import threading
import time
from datetime import datetime, time as dt_time
from django.utils import timezone
from ..models import Stock, ScannedResult


# Thread-safe global STOP flag
should_stop_scan = threading.Event()

def stop_scan():
    """Set the stop flag to halt any running scan"""
    should_stop_scan.set()

def is_market_hours():
    """Check if current time is within market hours (Mon-Fri, 09:00–15:30)"""
    now = datetime.now()
    is_weekday = now.weekday() < 5  # 0=Mon, 4=Fri
    market_open = dt_time(9, 0)
    market_close = dt_time(15, 30)
    return is_weekday and market_open <= now.time() <= market_close


class AutomaticScannerThread(threading.Thread):
    """Background thread for automatic scanning during market hours"""
    
    def __init__(self, callback, interval=60):
        super().__init__()
        self.callback = callback
        self.interval = interval
        self._stop_event = threading.Event()

    def run(self):
        while not self._stop_event.is_set() and not should_stop_scan.is_set():
            if is_market_hours():
                for stock_data in run_scan(mode="live"):
                    if self._stop_event.is_set() or should_stop_scan.is_set():
                        break
                    self.callback(stock_data)
            time.sleep(self.interval)

    def stop(self):
        self._stop_event.set()


def run_scan(mode="dummy", emit_callback=None):
    """
    Run stock scan and yield data for each stock
    mode: "dummy", "live", or "automatic"
    emit_callback: function to call with each stock_data (used for automatic mode)
    """
    # Reset stop flag at the start of every scan
    should_stop_scan.clear()
    
    # Get watchlist from database or use default
    try:
        watchlist = list(Stock.objects.filter(is_active=True).values_list('symbol', flat=True))
        if not watchlist:
            watchlist = ["ADANIENT", "ADANIPORTS", "APOLLOHOSP"]
    except:
        watchlist = ["ADANIENT", "ADANIPORTS", "APOLLOHOSP"]

    if mode == "dummy":
        for stock_symbol in watchlist:
            if should_stop_scan.is_set():
                break
                
            time.sleep(1)  # Simulate scanning delay
            
            stock_data = {
                "stock": stock_symbol,
                "signal": random.choice(["BUY", "SELL", "HOLD"]),
                "price": round(random.uniform(100, 5000), 2),
                "rsi": round(random.uniform(20, 80), 1),
                "supertrend": random.choice(["UP", "DOWN"]),
                "volume": random.randint(10000, 1000000),
                "timestamp": timezone.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
            # Save to database
            try:
                stock, _ = Stock.objects.get_or_create(symbol=stock_symbol)
                ScannedResult.objects.create(
                    stock=stock,
                    price=stock_data["price"],
                    volume=stock_data["volume"],
                    rsi=stock_data["rsi"],
                    supertrend=stock_data["supertrend"],
                    signal=stock_data["signal"]
                )
            except Exception as e:
                print(f"Error saving scan result: {e}")
            
            yield stock_data

    elif mode == "live":
        # Import broker client for live data
        try:
            from broker_integration.lib.dhanclient import DhanClient
            dhan_client = DhanClient()
        except ImportError:
            # Fallback to dummy data if broker client not available
            dhan_client = None
            
        for stock_symbol in watchlist:
            if should_stop_scan.is_set():
                break
                
            # Get live data from broker API
            if dhan_client:
                try:
                    # This would be replaced with actual API call
                    stock_data = dhan_client.get_stock_data(stock_symbol)
                except Exception as e:
                    print(f"Error fetching live data for {stock_symbol}: {e}")
                    # Fallback to dummy data
                    stock_data = {
                        "stock": stock_symbol,
                        "signal": random.choice(["BUY", "SELL", "HOLD"]),
                        "price": round(random.uniform(100, 5000), 2),
                        "rsi": round(random.uniform(20, 80), 1),
                        "supertrend": random.choice(["UP", "DOWN"]),
                        "volume": random.randint(10000, 1000000),
                        "timestamp": timezone.now().strftime("%Y-%m-%d %H:%M:%S")
                    }
            else:
                # Generate dummy data for live mode
                stock_data = {
                    "stock": stock_symbol,
                    "signal": random.choice(["BUY", "SELL", "HOLD"]),
                    "price": round(random.uniform(100, 5000), 2),
                    "rsi": round(random.uniform(20, 80), 1),
                    "supertrend": random.choice(["UP", "DOWN"]),
                    "volume": random.randint(10000, 1000000),
                    "timestamp": timezone.now().strftime("%Y-%m-%d %H:%M:%S")
                }
            
            # Save to database
            try:
                stock, _ = Stock.objects.get_or_create(symbol=stock_symbol)
                ScannedResult.objects.create(
                    stock=stock,
                    price=stock_data["price"],
                    volume=stock_data["volume"],
                    rsi=stock_data["rsi"],
                    supertrend=stock_data["supertrend"],
                    signal=stock_data["signal"]
                )
            except Exception as e:
                print(f"Error saving scan result: {e}")
            
            yield stock_data

    elif mode == "automatic":
        if not is_market_hours():
            yield {"message": "Scheduled scanner is out of market hours (Mon–Fri, 09:00–15:30)."}
            return
            
        if emit_callback is None:
            raise ValueError("emit_callback must be provided in automatic mode")
            
        thread = AutomaticScannerThread(emit_callback, interval=60)  # every 60 seconds
        thread.daemon = True
        thread.start()
        return thread 