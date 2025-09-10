import React, { useState, useEffect } from 'react';
import axios from 'axios';
import FundCard from './components/FundCard';
import PeerComparison from './components/PeerComparison';
import SummaryCards from './components/SummaryCards';
import './App.css';

const API_BASE_URL = 'http://localhost:8000/api';

function App() {
  const [dashboardData, setDashboardData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const fetchDashboardData = async () => {
    try {
      setLoading(true);
      const response = await axios.get(`${API_BASE_URL}/dashboard`);
      setDashboardData(response.data);
      setError(null);
    } catch (err) {
      setError('Failed to fetch dashboard data. Please make sure the backend server is running.');
      console.error('Error fetching dashboard data:', err);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="container">
        <div className="loading">
          <h2>Loading Portfolio Dashboard...</h2>
          <p>Please wait while we fetch your fund data.</p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="container">
        <div className="error">
          <h3>Error</h3>
          <p>{error}</p>
          <button onClick={fetchDashboardData} className="expand-button">
            Retry
          </button>
        </div>
      </div>
    );
  }

  if (!dashboardData) {
    return (
      <div className="container">
        <div className="error">
          <h3>No Data Available</h3>
          <p>Unable to load dashboard data.</p>
        </div>
      </div>
    );
  }

  return (
    <div className="App">
      <div className="container">
        <div className="header">
          <h1>Portfolio Monitoring Dashboard</h1>
          <p>Comprehensive view of fund performance and holdings</p>
        </div>

        <SummaryCards marketSummary={dashboardData.market_summary} />

        <div className="dashboard-grid">
          <div className="funds-section">
            <div className="funds-header">
              Fund Performance Overview
            </div>
            {dashboardData.funds.map((fund) => (
              <FundCard key={fund.id} fund={fund} />
            ))}
          </div>

          <PeerComparison peerComparisons={dashboardData.peer_comparisons} />
        </div>
      </div>
    </div>
  );
}

export default App;
