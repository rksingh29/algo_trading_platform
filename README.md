# Algo Trading Platform

A comprehensive Django-based algorithmic trading platform with real-time stock scanning, strategy building, and trade execution capabilities.

## 🚀 Features

### 📊 Web-Based Scanner App
- **Real-time Stock Scanning**: Scan stocks one-by-one with WebSocket updates
- **Multiple Modes**: Dummy, Live, and Automatic scanning modes
- **Market Hours Detection**: Automatic mode only runs during market hours (Mon-Fri, 09:00-15:30)
- **Thread-safe Operations**: Global stop flag for safe scan interruption
- **Database Storage**: All scan results stored in PostgreSQL/SQLite
- **Beautiful UI**: Modern, responsive dashboard with real-time updates

### 🎯 Strategy Builder App
- **Visual Strategy Builder**: Create trading strategies via web interface
- **Technical Indicators**: Support for RSI, MACD, SuperTrend, and more
- **Entry/Exit Criteria**: Define complex entry and exit conditions
- **Strategy Management**: Save, edit, and manage multiple strategies
- **Backtesting**: Test strategies on historical data

### 💼 Trade Execution App
- **Automated Trading**: Execute trades based on strategy signals
- **Demo/Live Modes**: Safe demo mode for testing, live mode for real trading
- **Order Management**: Place, modify, and cancel orders
- **Position Tracking**: Monitor open positions and P&L
- **Risk Management**: Built-in stop-loss and take-profit mechanisms

### 🔐 User Management
- **Authentication**: Django-based user authentication
- **Role-based Access**: Admin and trader roles
- **User Dashboard**: Personal strategy list, trades, and P&L tracking
- **Security**: JWT tokens and secure API access

### 🔌 Multi-Broker Support
- **Modular Design**: Plug-and-play broker integration
- **Supported Brokers**: Dhan, Zerodha Kite Connect, Angel One
- **Unified Interface**: Consistent API across different brokers
- **Account Management**: Multiple broker accounts per user

## 🛠 Tech Stack

- **Backend**: Django 4.2.7 (Python)
- **Real-time**: Django Channels + WebSockets
- **Database**: PostgreSQL (production) / SQLite (development)
- **Task Queue**: Celery + Redis
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Broker APIs**: Modular integration (Dhan, Zerodha, Angel One)

## 📁 Project Structure

```
algo_trading_platform/
├── algo_trading_platform/          # Main Django project
│   ├── settings.py                 # Django settings
│   ├── urls.py                     # Main URL configuration
│   ├── asgi.py                     # ASGI configuration for WebSockets
│   └── wsgi.py                     # WSGI configuration
├── web_scanner/                    # Real-time stock scanner app
│   ├── models.py                   # Stock, ScannedResult models
│   ├── views.py                    # Scanner dashboard views
│   ├── consumers.py                # WebSocket consumers
│   ├── lib/scanner.py              # Scanner logic (dummy/live/automatic)
│   └── templates/                  # Scanner UI templates
├── strategy_builder/               # Strategy creation app
├── trade_execution/                # Trade execution app
├── user_management/                # User authentication & management
├── broker_integration/             # Multi-broker support
│   ├── models.py                   # Broker account models
│   └── lib/dhanclient.py           # Dhan API wrapper
├── static/                         # Static files (CSS, JS)
├── templates/                      # Base templates
├── logs/                           # Application logs
├── requirements.txt                # Python dependencies
└── README.md                       # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- PostgreSQL (optional, SQLite for development)
- Redis (for Celery tasks)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd algo_trading_platform
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create superuser**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```

7. **Access the platform**
   - Main Scanner: http://localhost:8000/
   - Admin Panel: http://localhost:8000/admin/

## 📊 Scanner Modes

### 🎲 Dummy Mode
- Generates random stock data for testing
- 1-second delay between stocks
- Perfect for development and demonstration

### 📡 Live Mode
- Connects to real broker APIs
- Fetches live market data
- Uses actual stock prices and indicators

### ⏰ Automatic Mode
- Runs continuously during market hours
- Scheduled scanning every 60 seconds
- Real-time WebSocket updates
- Automatic market hours detection

## 🔧 Configuration

### Environment Variables
Create a `.env` file in the project root:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
DATABASE_URL=sqlite:///db.sqlite3
REDIS_URL=redis://localhost:6379/0
```

### Broker Configuration
Configure your broker accounts through the admin panel or API:

1. Go to Admin Panel → Broker Integration
2. Add your broker account details
3. Set API keys and secrets
4. Choose demo or live mode

## 🧪 Testing

### Run Tests
```bash
python manage.py test
```

### Test Scanner
1. Start the development server
2. Go to http://localhost:8000/
3. Select "Dummy Mode" and click "Start Scan"
4. Watch real-time updates in the table

## 🔒 Security Features

- **Demo Mode Default**: All new users start in demo mode
- **API Key Encryption**: Broker API keys are encrypted in database
- **User Isolation**: Users can only access their own data
- **Rate Limiting**: API rate limiting to prevent abuse
- **Audit Logging**: All trading activities are logged

## 🚀 Production Deployment

### Using Docker
```bash
docker-compose up -d
```

### Manual Deployment
1. Set `DEBUG=False` in settings
2. Configure PostgreSQL database
3. Set up Redis for Celery
4. Configure static files serving
5. Set up SSL certificates
6. Configure environment variables

## 📈 Future Enhancements

- **Advanced Indicators**: More technical indicators (Bollinger Bands, Stochastic, etc.)
- **Machine Learning**: ML-based signal generation
- **Mobile App**: React Native mobile application
- **Advanced Analytics**: Portfolio analytics and reporting
- **Social Trading**: Copy trading and social features
- **Multi-Exchange**: Support for multiple exchanges
- **Backtesting Engine**: Advanced backtesting capabilities

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## ⚠️ Disclaimer

This software is for educational and development purposes only. Trading involves substantial risk of loss and is not suitable for all investors. Always test thoroughly in demo mode before using real money.

## 🆘 Support

For support and questions:
- Create an issue on GitHub
- Check the documentation
- Review the code comments

---

**Happy Trading! 📈** 