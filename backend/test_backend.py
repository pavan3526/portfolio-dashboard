# Test script to verify backend logic
# This can be run when Python is available

def test_data_service():
    """Test the data service functionality"""
    try:
        # Import the data service
        from data_service import get_dashboard_data, generate_fund_data
        
        # Test fund generation
        funds = generate_fund_data()
        print(f"✅ Generated {len(funds)} funds")
        
        # Test dashboard data
        dashboard = get_dashboard_data()
        print(f"✅ Dashboard data generated successfully")
        print(f"   - Funds: {len(dashboard.funds)}")
        print(f"   - Peer comparisons: {len(dashboard.peer_comparisons)}")
        print(f"   - Total AUM: ${dashboard.market_summary['total_aum']:,.2f}")
        
        # Test individual fund
        fund = funds[0]
        print(f"✅ Sample fund: {fund.name}")
        print(f"   - Strategy: {fund.strategy}")
        print(f"   - Holdings: {len(fund.holdings)}")
        print(f"   - Total Value: ${fund.total_value:,.2f}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_models():
    """Test the Pydantic models"""
    try:
        from models import Fund, Holding, FundStrategy
        
        # Test holding creation
        holding = Holding(
            ticker="AAPL",
            company_name="Apple Inc.",
            shares=100,
            current_price=175.50,
            market_value=17550.0,
            weight_percentage=10.0,
            sector="Technology"
        )
        print(f"✅ Holding model works: {holding.ticker}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Testing Portfolio Dashboard Backend")
    print("=" * 50)
    
    # Test models
    print("\n1. Testing Pydantic Models...")
    test_models()
    
    # Test data service
    print("\n2. Testing Data Service...")
    test_data_service()
    
    print("\n✅ All tests completed!")
    print("\nTo run the full application:")
    print("1. Install Python 3.11+ and pip")
    print("2. Run: pip install -r requirements.txt")
    print("3. Run: python main.py")
    print("4. Visit: http://localhost:8000/docs")
