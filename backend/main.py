from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List
import uvicorn
from models import Fund, DashboardData, PeerComparison
from data_service import get_dashboard_data

app = FastAPI(
    title="Portfolio Monitoring Dashboard API",
    description="API for portfolio management dashboard",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React app URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Portfolio Monitoring Dashboard API"}

@app.get("/api/dashboard", response_model=DashboardData)
async def get_dashboard():
    """Get complete dashboard data"""
    try:
        return get_dashboard_data()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/funds", response_model=List[Fund])
async def get_funds():
    """Get all funds"""
    try:
        dashboard_data = get_dashboard_data()
        return dashboard_data.funds
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/funds/{fund_id}", response_model=Fund)
async def get_fund(fund_id: str):
    """Get specific fund by ID"""
    try:
        dashboard_data = get_dashboard_data()
        fund = next((f for f in dashboard_data.funds if f.id == fund_id), None)
        if not fund:
            raise HTTPException(status_code=404, detail="Fund not found")
        return fund
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/peer-comparisons", response_model=List[PeerComparison])
async def get_peer_comparisons():
    """Get peer comparison data"""
    try:
        dashboard_data = get_dashboard_data()
        return dashboard_data.peer_comparisons
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/funds/{fund_id}/peer-comparison", response_model=PeerComparison)
async def get_fund_peer_comparison(fund_id: str):
    """Get peer comparison for specific fund"""
    try:
        dashboard_data = get_dashboard_data()
        comparison = next((c for c in dashboard_data.peer_comparisons if c.fund_id == fund_id), None)
        if not comparison:
            raise HTTPException(status_code=404, detail="Peer comparison not found")
        return comparison
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
