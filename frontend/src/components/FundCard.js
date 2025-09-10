import React, { useState } from 'react';

const FundCard = ({ fund }) => {
  const [isExpanded, setIsExpanded] = useState(false);

  const formatCurrency = (value) => {
    return new Intl.NumberFormat('en-US', {
      style: 'currency',
      currency: 'USD',
      minimumFractionDigits: 0,
      maximumFractionDigits: 0,
    }).format(value);
  };

  const formatPercentage = (value) => {
    return `${value > 0 ? '+' : ''}${value.toFixed(2)}%`;
  };

  const getPerformanceColor = (value) => {
    return value >= 0 ? 'positive' : 'negative';
  };

  const toggleExpanded = () => {
    setIsExpanded(!isExpanded);
  };

  return (
    <div className="fund-card">
      <div className="fund-header">
        <div>
          <div className="fund-name">{fund.name}</div>
          <div className="fund-strategy">{fund.strategy}</div>
        </div>
        <div>
          <div style={{ fontSize: '1.1rem', fontWeight: 'bold', marginBottom: '0.5rem' }}>
            {formatCurrency(fund.total_value)}
          </div>
          <button className="expand-button" onClick={toggleExpanded}>
            {isExpanded ? 'Hide Details' : 'View Holdings'}
          </button>
        </div>
      </div>

      <div className="fund-metrics">
        <div className="metric">
          <div className="metric-label">1 Day</div>
          <div className={`metric-value ${getPerformanceColor(fund.performance_metrics.total_return_1d)}`}>
            {formatPercentage(fund.performance_metrics.total_return_1d)}
          </div>
        </div>
        <div className="metric">
          <div className="metric-label">1 Week</div>
          <div className={`metric-value ${getPerformanceColor(fund.performance_metrics.total_return_1w)}`}>
            {formatPercentage(fund.performance_metrics.total_return_1w)}
          </div>
        </div>
        <div className="metric">
          <div className="metric-label">1 Month</div>
          <div className={`metric-value ${getPerformanceColor(fund.performance_metrics.total_return_1m)}`}>
            {formatPercentage(fund.performance_metrics.total_return_1m)}
          </div>
        </div>
        <div className="metric">
          <div className="metric-label">3 Months</div>
          <div className={`metric-value ${getPerformanceColor(fund.performance_metrics.total_return_3m)}`}>
            {formatPercentage(fund.performance_metrics.total_return_3m)}
          </div>
        </div>
        <div className="metric">
          <div className="metric-label">1 Year</div>
          <div className={`metric-value ${getPerformanceColor(fund.performance_metrics.total_return_1y)}`}>
            {formatPercentage(fund.performance_metrics.total_return_1y)}
          </div>
        </div>
        <div className="metric">
          <div className="metric-label">YTD</div>
          <div className={`metric-value ${getPerformanceColor(fund.performance_metrics.total_return_ytd)}`}>
            {formatPercentage(fund.performance_metrics.total_return_ytd)}
          </div>
        </div>
        <div className="metric">
          <div className="metric-label">Sharpe Ratio</div>
          <div className="metric-value">
            {fund.performance_metrics.sharpe_ratio.toFixed(2)}
          </div>
        </div>
        <div className="metric">
          <div className="metric-label">Volatility</div>
          <div className="metric-value">
            {fund.performance_metrics.volatility.toFixed(1)}%
          </div>
        </div>
      </div>

      {isExpanded && (
        <div className="holdings-details">
          <h4 style={{ marginBottom: '1rem', color: '#667eea' }}>Holdings Breakdown</h4>
          <table className="holdings-table">
            <thead>
              <tr>
                <th>Ticker</th>
                <th>Company</th>
                <th>Sector</th>
                <th>Shares</th>
                <th>Price</th>
                <th>Market Value</th>
                <th>Weight</th>
              </tr>
            </thead>
            <tbody>
              {fund.holdings.map((holding, index) => (
                <tr key={index}>
                  <td style={{ fontWeight: 'bold' }}>{holding.ticker}</td>
                  <td>{holding.company_name}</td>
                  <td>{holding.sector}</td>
                  <td>{holding.shares.toLocaleString()}</td>
                  <td>{formatCurrency(holding.current_price)}</td>
                  <td>{formatCurrency(holding.market_value)}</td>
                  <td>{holding.weight_percentage.toFixed(2)}%</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
};

export default FundCard;
