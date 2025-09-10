# Portfolio Monitoring Dashboard

A comprehensive portfolio monitoring dashboard for Portfolio Managers overseeing multiple funds.
The dashboard provides visibility into fund performance over time, detailed holdings breakdown, and peer comparison functionality.

## Features

- **Fund Performance Overview**: Real-time performance metrics across multiple time periods (1D, 1W, 1M, 3M, 1Y, YTD)
- **Detailed Holdings View**: Expandable fund cards showing individual stock holdings with sector breakdown
- **Peer Comparison**: Performance ranking against peer groups with percentile analysis
- **Market Summary**: High-level overview of total AUM, fund count, and performance metrics
- **Responsive Design**: Modern, mobile-friendly interface
- **Real-time Data**: Mock data service simulating real-time portfolio updates

### Tech Stack
- **Backend**: FastAPI (Python)
- **Frontend**: React 18
- **Styling**: CSS3 with modern design patterns
- **Data**: Mock data service with realistic NYSE stock data
- **Deployment**: Docker containerization

### Project Structure
```
portfolio-dashboard/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── models.py            # Pydantic data models
│   ├── data_service.py      # Mock data generation
│   ├── requirements.txt     # Python dependencies
│   └── Dockerfile           # Backend container config
├── frontend/
│   ├── src/
│   │   ├── components/      # React components
│   │   │   ├── FundCard.js
│   │   │   ├── PeerComparison.js
│   │   │   └── SummaryCards.js
│   │   ├── App.js           # Main React component
│   │   ├── App.css          # Component styles
│   │   ├── index.js         # React entry point
│   │   └── index.css        # Global styles
│   ├── public/
│   │   └── index.html       # HTML template
│   ├── package.json         # Node.js dependencies
│   └── Dockerfile           # Frontend container config
├── docker-compose.yml       # Multi-container orchestration
└── README.md               # This file
```

## Quick Start

### Prerequisites
- Docker  and Docker Compose
- OR Python 3.11+ and Node.js 18+ (for local development)

### Using Docker (Recommended)

1. **Clone the repository**
   ```bash
   git clone https://github.com/pavan3526/portfolio-dashboard.git
   cd portfolio-dashboard
   ```

2. **Start the application**
   ```bash
   docker-compose up --build
   ```

3. **Access the application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

### Local Development

#### Backend Setup
```bash
cd backend
pip install -r requirements.txt
python main.py
```

#### Frontend Setup
```bash
cd frontend
npm install
npm start
```

## Data Models

### Fund
- **ID**: Unique identifier
- **Name**: Fund name
- **Strategy**: Investment strategy (Growth, Value, Tech, Dividend, Balanced)
- **Total Value**: Current assets under management
- **Inception Date**: Fund launch date
- **Holdings**: List of individual stock positions
- **Performance Metrics**: Risk and return statistics
- **Peer Group**: Comparison category

### Holdings
- **Ticker**: Stock symbol
- **Company Name**: Full company name
- **Shares**: Number of shares held
- **Current Price**: Latest stock price
- **Market Value**: Total position value
- **Weight Percentage**: Portfolio allocation
- **Sector**: Industry classification

### Performance Metrics
- **Returns**: 1D, 1W, 1M, 3M, 1Y, YTD performance
- **Risk Metrics**: Sharpe ratio, volatility, maximum drawdown

## 🔌 API Endpoints

### Dashboard
- `GET /api/dashboard` - Complete dashboard data
- `GET /api/funds` - All funds
- `GET /api/funds/{fund_id}` - Specific fund details
- `GET /api/peer-comparisons` - All peer comparisons
- `GET /api/funds/{fund_id}/peer-comparison` - Fund-specific peer comparison

### API Documentation
Visit http://localhost:8000/docs for interactive API documentation.

## UI Components

### SummaryCards
Displays high-level portfolio metrics:
- Total number of funds
- Total Assets Under Management (AUM)
- Average 1-year performance
- Best performing fund

### FundCard
Expandable cards showing:
- Fund name and strategy
- Performance metrics across time periods
- Risk statistics (Sharpe ratio, volatility)
- Detailed holdings table (expandable)

### PeerComparison
Performance ranking showing:
- Percentile ranking within peer group
- Fund vs. peer average returns
- Outperformance/underperformance metrics
- Color-coded performance indicators

##Configuration

### Environment Variables
- `PYTHONPATH`: Backend Python path
- `PORT`: Service ports (default: 8000 for backend, 3000 for frontend)

### Customization
- **Mock Data**: Modify `backend/data_service.py` to customize fund data
- **Styling**: Update CSS files in `frontend/src/`
- **API Endpoints**: Extend `backend/main.py` for additional functionality

## Assumptions Made

1. **Data Source**: Mock data simulating NYSE-listed companies
2. **Real-time Updates**: Data refreshes on page load (can be extended for real-time)
3. **Peer Groups**: Predefined peer categories (Large Cap Growth, Value, etc.)
4. **Performance Metrics**: Standard risk/return calculations
5. **Responsive Design**: Mobile-first approach with desktop optimization


### Common Issues

1. **Port Conflicts**: Ensure ports 3000 and 8000 are available
2. **Docker Issues**: Try `docker-compose down` then `docker-compose up --build`
3. **Node Modules**: Delete `node_modules` and run `npm install` again
4. **Python Dependencies**: Ensure Python 3.11+ is installed

### Support
For issues and questions, please create an issue in the repository.
