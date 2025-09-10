import random
from datetime import datetime, timedelta
from typing import List
from models import Fund, Holding, FundStrategy, PerformanceMetrics, PeerComparison, DashboardData

# Mock stock data for NYSE companies
NYSE_STOCKS = [
    {"ticker": "AAPL", "name": "Apple Inc.", "sector": "Technology", "price": 175.50},
    {"ticker": "MSFT", "name": "Microsoft Corporation", "sector": "Technology", "price": 378.85},
    {"ticker": "GOOGL", "name": "Alphabet Inc.", "sector": "Technology", "price": 142.30},
    {"ticker": "AMZN", "name": "Amazon.com Inc.", "sector": "Consumer Discretionary", "price": 155.20},
    {"ticker": "TSLA", "name": "Tesla Inc.", "sector": "Consumer Discretionary", "price": 248.50},
    {"ticker": "META", "name": "Meta Platforms Inc.", "sector": "Technology", "price": 320.15},
    {"ticker": "NVDA", "name": "NVIDIA Corporation", "sector": "Technology", "price": 875.30},
    {"ticker": "JPM", "name": "JPMorgan Chase & Co.", "sector": "Financials", "price": 175.80},
    {"ticker": "JNJ", "name": "Johnson & Johnson", "sector": "Healthcare", "price": 158.90},
    {"ticker": "V", "name": "Visa Inc.", "sector": "Financials", "price": 245.60},
    {"ticker": "PG", "name": "Procter & Gamble Co.", "sector": "Consumer Staples", "price": 152.40},
    {"ticker": "UNH", "name": "UnitedHealth Group Inc.", "sector": "Healthcare", "price": 525.70},
    {"ticker": "HD", "name": "Home Depot Inc.", "sector": "Consumer Discretionary", "price": 345.20},
    {"ticker": "MA", "name": "Mastercard Inc.", "sector": "Financials", "price": 425.80},
    {"ticker": "DIS", "name": "Walt Disney Co.", "sector": "Communication Services", "price": 95.30},
    {"ticker": "ADBE", "name": "Adobe Inc.", "sector": "Technology", "price": 580.40},
    {"ticker": "CRM", "name": "Salesforce Inc.", "sector": "Technology", "price": 245.70},
    {"ticker": "NFLX", "name": "Netflix Inc.", "sector": "Communication Services", "price": 485.20},
    {"ticker": "PYPL", "name": "PayPal Holdings Inc.", "sector": "Financials", "price": 58.90},
    {"ticker": "INTC", "name": "Intel Corporation", "sector": "Technology", "price": 35.40},
]

def generate_random_holdings(num_holdings: int = 8) -> List[Holding]:
    """Generate random holdings for a fund"""
    selected_stocks = random.sample(NYSE_STOCKS, min(num_holdings, len(NYSE_STOCKS)))
    holdings = []
    total_value = 0
    
    for stock in selected_stocks:
        shares = random.randint(100, 10000)
        price = stock["price"] * (0.8 + random.random() * 0.4)  # Add some price variation
        market_value = shares * price
        total_value += market_value
        
        holdings.append(Holding(
            ticker=stock["ticker"],
            company_name=stock["name"],
            shares=shares,
            current_price=round(price, 2),
            market_value=round(market_value, 2),
            weight_percentage=0.0,  # Will be calculated after
            sector=stock["sector"]
        ))
    
    # Calculate weight percentages
    for holding in holdings:
        holding.weight_percentage = round((holding.market_value / total_value) * 100, 2)
    
    return holdings

def generate_performance_metrics() -> PerformanceMetrics:
    """Generate random performance metrics"""
    return PerformanceMetrics(
        total_return_1d=round(random.uniform(-3, 3), 2),
        total_return_1w=round(random.uniform(-5, 5), 2),
        total_return_1m=round(random.uniform(-8, 8), 2),
        total_return_3m=round(random.uniform(-12, 12), 2),
        total_return_1y=round(random.uniform(-20, 25), 2),
        total_return_ytd=round(random.uniform(-15, 20), 2),
        sharpe_ratio=round(random.uniform(0.5, 2.5), 2),
        volatility=round(random.uniform(10, 30), 2),
        max_drawdown=round(random.uniform(-25, -5), 2)
    )

def generate_fund_data() -> List[Fund]:
    """Generate mock fund data"""
    funds = []
    fund_names = [
        "Tech Growth Fund",
        "Value Opportunity Fund", 
        "Dividend Income Fund",
        "Balanced Growth Fund",
        "Large Cap Growth Fund",
        "Small Cap Value Fund"
    ]
    
    strategies = [FundStrategy.GROWTH, FundStrategy.VALUE, FundStrategy.TECH, 
                 FundStrategy.DIVIDEND, FundStrategy.BALANCED, FundStrategy.GROWTH]
    
    peer_groups = ["Large Cap Growth", "Value", "Dividend", "Balanced", "Large Cap Growth", "Small Cap"]
    
    for i, (name, strategy, peer_group) in enumerate(zip(fund_names, strategies, peer_groups)):
        holdings = generate_random_holdings()
        total_value = sum(h.market_value for h in holdings)
        
        fund = Fund(
            id=f"fund_{i+1}",
            name=name,
            strategy=strategy,
            total_value=round(total_value, 2),
            inception_date=datetime.now() - timedelta(days=random.randint(365, 3650)),
            holdings=holdings,
            performance_metrics=generate_performance_metrics().__dict__,
            peer_group=peer_group
        )
        funds.append(fund)
    
    return funds

def generate_peer_comparisons(funds: List[Fund]) -> List[PeerComparison]:
    """Generate peer comparison data"""
    comparisons = []
    
    for fund in funds:
        peer_avg_return = round(random.uniform(-10, 15), 2)
        fund_return = fund.performance_metrics["total_return_1y"]
        outperformance = round(fund_return - peer_avg_return, 2)
        percentile_rank = round(random.uniform(20, 95), 1)
        
        comparisons.append(PeerComparison(
            fund_id=fund.id,
            fund_name=fund.name,
            peer_group=fund.peer_group,
            percentile_rank=percentile_rank,
            peer_average_return=peer_avg_return,
            fund_return=fund_return,
            outperformance=outperformance
        ))
    
    return comparisons

def get_dashboard_data() -> DashboardData:
    """Generate complete dashboard data"""
    funds = generate_fund_data()
    peer_comparisons = generate_peer_comparisons(funds)
    
    market_summary = {
        "total_funds": len(funds),
        "total_aum": round(sum(f.total_value for f in funds), 2),
        "avg_performance_1y": round(sum(f.performance_metrics["total_return_1y"] for f in funds) / len(funds), 2),
        "best_performing_fund": max(funds, key=lambda f: f.performance_metrics["total_return_1y"]).name,
        "worst_performing_fund": min(funds, key=lambda f: f.performance_metrics["total_return_1y"]).name
    }
    
    return DashboardData(
        funds=funds,
        peer_comparisons=peer_comparisons,
        market_summary=market_summary
    )
