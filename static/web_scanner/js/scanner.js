// WebSocket connection for real-time scanner
const socket = new WebSocket(`ws://${window.location.host}/ws/scanner/`);

// DOM elements
const scanBtn = document.getElementById('scanBtn');
const stopBtn = document.getElementById('stopBtn');
const statusDiv = document.getElementById('status');
const stockTableBody = document.getElementById('stockTableBody');
const modeRadios = document.getElementsByName('scanMode');
const navTabs = document.querySelectorAll('.nav-tab');
const tabContents = document.querySelectorAll('.tab-content');

// Stock data storage
let stockDataMap = new Map();
let selectedMode = 'dummy'; // Default mode

// Mode selection handler
modeRadios.forEach(radio => {
    radio.addEventListener('change', () => {
        selectedMode = document.querySelector('input[name="scanMode"]:checked').value;
        console.log(`Mode changed to: ${selectedMode}`);
    });
});

// Tab navigation
navTabs.forEach(tab => {
    tab.addEventListener('click', () => {
        const targetTab = tab.getAttribute('data-tab');
        
        // Update active tab
        navTabs.forEach(t => t.classList.remove('active'));
        tab.classList.add('active');
        
        // Update active content
        tabContents.forEach(content => content.classList.remove('active'));
        document.getElementById(`${targetTab}Tab`).classList.add('active');
        
        // Load content based on tab
        if (targetTab === 'history') {
            loadScanHistory();
        } else if (targetTab === 'stocks') {
            loadStocks();
        }
    });
});

// WebSocket event handlers
socket.onopen = function(e) {
    console.log('Connected to scanner WebSocket');
    showStatus('Connected to scanner', 'connected');
};

socket.onmessage = function(e) {
    const data = JSON.parse(e.data);
    console.log('Received:', data);
    
    switch(data.type) {
        case 'connected':
            showStatus(data.message, 'connected');
            break;
        case 'scanning_started':
            showStatus(data.message, 'scanning');
            scanBtn.disabled = true;
            stopBtn.disabled = false;
            scanBtn.textContent = '🔄 Scanning...';
            stockDataMap.clear();
            clearTable();
            break;
        case 'stock_data':
            handleStockData(data.data);
            break;
        case 'info':
            if (data.data && data.data.message) {
                showStatus(data.data.message, 'scanning');
            }
            break;
        case 'scan_stopped':
            showStatus(data.message || 'Scan stopped.', 'completed');
            scanBtn.disabled = false;
            stopBtn.disabled = true;
            scanBtn.textContent = '🚀 Start Scan';
            break;
    }
};

socket.onclose = function(e) {
    console.log('Disconnected from scanner');
    showStatus('Disconnected from scanner', 'disconnected');
};

socket.onerror = function(e) {
    console.error('WebSocket error:', e);
    showStatus('Connection error', 'disconnected');
};

// Button event handlers
scanBtn.addEventListener('click', () => {
    socket.send(JSON.stringify({
        type: 'start_scan',
        mode: selectedMode
    }));
});

stopBtn.addEventListener('click', () => {
    socket.send(JSON.stringify({
        type: 'stop_scan'
    }));
});

// Helper functions
function showStatus(message, type) {
    statusDiv.textContent = message;
    statusDiv.className = `status ${type}`;
    statusDiv.style.display = 'block';
}

function clearTable() {
    stockTableBody.innerHTML = '';
}

function handleStockData(stockData) {
    stockDataMap.set(stockData.stock, stockData);
    updateStockTable(stockData);
    
    // Re-enable button after all stocks are scanned (dummy/live only)
    if ((selectedMode === 'dummy' || selectedMode === 'live') && stockDataMap.size >= 3) {
        setTimeout(() => {
            scanBtn.disabled = false;
            stopBtn.disabled = true;
            scanBtn.textContent = '🚀 Start Scan';
            showStatus('Scan completed!', 'completed');
        }, 1000);
    }
}

function updateStockTable(stockData) {
    const emptyState = stockTableBody.querySelector('.empty-state');
    if (emptyState) {
        emptyState.remove();
    }
    
    let existingRow = stockTableBody.querySelector(`[data-stock="${stockData.stock}"]`);
    
    if (existingRow) {
        updateRow(existingRow, stockData);
    } else {
        const newRow = createRow(stockData);
        stockTableBody.appendChild(newRow);
    }
}

function createRow(stockData) {
    const row = document.createElement('tr');
    row.setAttribute('data-stock', stockData.stock);
    
    row.innerHTML = `
        <td><strong>${stockData.stock}</strong></td>
        <td class="signal-${stockData.signal?.toLowerCase?.()}">${stockData.signal || ''}</td>
        <td>₹${stockData.price?.toLocaleString?.() || ''}</td>
        <td>${stockData.rsi || ''}</td>
        <td class="supertrend-${stockData.supertrend?.toLowerCase?.()}">${stockData.supertrend || ''}</td>
        <td>${stockData.volume?.toLocaleString?.() || ''}</td>
        <td>${stockData.timestamp || ''}</td>
    `;
    
    row.style.animation = 'highlight 0.5s ease-in-out';
    return row;
}

function updateRow(row, stockData) {
    row.innerHTML = `
        <td><strong>${stockData.stock}</strong></td>
        <td class="signal-${stockData.signal?.toLowerCase?.()}">${stockData.signal || ''}</td>
        <td>₹${stockData.price?.toLocaleString?.() || ''}</td>
        <td>${stockData.rsi || ''}</td>
        <td class="supertrend-${stockData.supertrend?.toLowerCase?.()}">${stockData.supertrend || ''}</td>
        <td>${stockData.volume?.toLocaleString?.() || ''}</td>
        <td>${stockData.timestamp || ''}</td>
    `;
    
    row.style.animation = 'update 0.3s ease-in-out';
}

async function loadScanHistory() {
    try {
        const response = await fetch('/api/results/');
        const data = await response.json();
        
        const historyContent = document.getElementById('historyContent');
        if (data.results && data.results.length > 0) {
            const table = createHistoryTable(data.results);
            historyContent.innerHTML = '';
            historyContent.appendChild(table);
        } else {
            historyContent.innerHTML = '<p>No scan history available.</p>';
        }
    } catch (error) {
        console.error('Error loading scan history:', error);
        document.getElementById('historyContent').innerHTML = '<p>Error loading scan history.</p>';
    }
}

async function loadStocks() {
    try {
        const response = await fetch('/api/stocks/');
        const data = await response.json();
        
        const stocksContent = document.getElementById('stocksContent');
        if (data.stocks && data.stocks.length > 0) {
            const table = createStocksTable(data.stocks);
            stocksContent.innerHTML = '';
            stocksContent.appendChild(table);
        } else {
            stocksContent.innerHTML = '<p>No stocks available.</p>';
        }
    } catch (error) {
        console.error('Error loading stocks:', error);
        document.getElementById('stocksContent').innerHTML = '<p>Error loading stocks.</p>';
    }
}

function createHistoryTable(results) {
    const table = document.createElement('table');
    table.className = 'stock-table';
    
    table.innerHTML = `
        <thead>
            <tr>
                <th>Stock</th>
                <th>Signal</th>
                <th>Price</th>
                <th>RSI</th>
                <th>SuperTrend</th>
                <th>Volume</th>
                <th>Timestamp</th>
            </tr>
        </thead>
        <tbody>
            ${results.map(result => `
                <tr>
                    <td><strong>${result.stock}</strong></td>
                    <td class="signal-${result.signal?.toLowerCase?.()}">${result.signal || ''}</td>
                    <td>₹${result.price?.toLocaleString?.() || ''}</td>
                    <td>${result.rsi || ''}</td>
                    <td class="supertrend-${result.supertrend?.toLowerCase?.()}">${result.supertrend || ''}</td>
                    <td>${result.volume?.toLocaleString?.() || ''}</td>
                    <td>${result.timestamp || ''}</td>
                </tr>
            `).join('')}
        </tbody>
    `;
    
    return table;
}

function createStocksTable(stocks) {
    const table = document.createElement('table');
    table.className = 'stock-table';
    
    table.innerHTML = `
        <thead>
            <tr>
                <th>Symbol</th>
                <th>Name</th>
                <th>Exchange</th>
                <th>Status</th>
            </tr>
        </thead>
        <tbody>
            ${stocks.map(stock => `
                <tr>
                    <td><strong>${stock.symbol}</strong></td>
                    <td>${stock.name || ''}</td>
                    <td>${stock.exchange || ''}</td>
                    <td>${stock.is_active ? 'Active' : 'Inactive'}</td>
                </tr>
            `).join('')}
        </tbody>
    `;
    
    return table;
}

// Add CSS animations
const style = document.createElement('style');
style.textContent = `
    @keyframes highlight {
        0% { background-color: #fff3cd; }
        100% { background-color: transparent; }
    }
    
    @keyframes update {
        0% { background-color: #d4edda; }
        100% { background-color: transparent; }
    }
`;
document.head.appendChild(style); 