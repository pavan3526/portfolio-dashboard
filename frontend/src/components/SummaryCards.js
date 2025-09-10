import React from 'react';

const SummaryCards = ({ marketSummary }) => {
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

  return (
    <div className="summary-cards">
      <div className="summary-card">
        <h3>Total Funds</h3>
        <div className="value">{marketSummary.total_funds}</div>
      </div>
      
      <div className="summary-card">
        <h3>Total AUM</h3>
        <div className="value">{formatCurrency(marketSummary.total_aum)}</div>
      </div>
      
      <div className="summary-card">
        <h3>Avg Performance (1Y)</h3>
        <div className={`value ${marketSummary.avg_performance_1y >= 0 ? 'positive' : 'negative'}`}>
          {formatPercentage(marketSummary.avg_performance_1y)}
        </div>
      </div>
      
      <div className="summary-card">
        <h3>Best Performer</h3>
        <div className="value" style={{ fontSize: '1rem' }}>
          {marketSummary.best_performing_fund}
        </div>
      </div>
    </div>
  );
};

export default SummaryCards;
