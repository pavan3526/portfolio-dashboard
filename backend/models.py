from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from enum import Enum

class FundStrategy(str, Enum):
    GROWTH = "growth"
    VALUE = "value"
    TECH = "tech"
    DIVIDEND = "dividend"
    BALANCED = "balanced"

class Holding(BaseModel):
    ticker: str
    company_name: str
    shares: int
    current_price: float
    market_value: float
    weight_percentage: float
    sector: str

class Fund(BaseModel):
    id: str
    name: str
    strategy: FundStrategy
    total_value: float
    inception_date: datetime
    holdings: List[Holding]
    performance_metrics: dict
    peer_group: str

class PerformanceMetrics(BaseModel):
    total_return_1d: float
    total_return_1w: float
    total_return_1m: float
    total_return_3m: float
    total_return_1y: float
    total_return_ytd: float
    sharpe_ratio: float
    volatility: float
    max_drawdown: float

class PeerComparison(BaseModel):
    fund_id: str
    fund_name: str
    peer_group: str
    percentile_rank: float
    peer_average_return: float
    fund_return: float
    outperformance: float

class DashboardData(BaseModel):
    funds: List[Fund]
    peer_comparisons: List[PeerComparison]
    market_summary: dict
