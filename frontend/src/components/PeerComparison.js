import React from 'react';

const PeerComparison = ({ peerComparisons }) => {
  const formatPercentage = (value) => {
    return `${value > 0 ? '+' : ''}${value.toFixed(2)}%`;
  };

  const getOutperformanceColor = (value) => {
    return value >= 0 ? 'positive' : 'negative';
  };

  const getRankColor = (rank) => {
    if (rank >= 80) return '#4caf50';
    if (rank >= 60) return '#8bc34a';
    if (rank >= 40) return '#ffc107';
    if (rank >= 20) return '#ff9800';
    return '#f44336';
  };

  return (
    <div className="peer-comparison">
      <h3>Peer Comparison</h3>
      <p style={{ color: '#666', marginBottom: '1rem', fontSize: '0.9rem' }}>
        Performance vs. peer group average (1-year returns)
      </p>
      
      {peerComparisons.map((comparison, index) => (
        <div key={index} className="peer-item">
          <div>
            <div className="peer-name">{comparison.fund_name}</div>
            <div style={{ fontSize: '0.8rem', color: '#666' }}>
              {comparison.peer_group}
            </div>
          </div>
          <div style={{ textAlign: 'right' }}>
            <div 
              className="peer-rank" 
              style={{ backgroundColor: getRankColor(comparison.percentile_rank) + '20', 
                       color: getRankColor(comparison.percentile_rank) }}
            >
              {comparison.percentile_rank.toFixed(1)}th percentile
            </div>
            <div style={{ fontSize: '0.9rem', marginTop: '0.25rem' }}>
              <div>
                Fund: <span className={getOutperformanceColor(comparison.fund_return)}>
                  {formatPercentage(comparison.fund_return)}
                </span>
              </div>
              <div style={{ fontSize: '0.8rem', color: '#666' }}>
                Peer Avg: {formatPercentage(comparison.peer_average_return)}
              </div>
              <div style={{ fontSize: '0.8rem', fontWeight: 'bold' }}>
                {comparison.outperformance >= 0 ? '+' : ''}{formatPercentage(comparison.outperformance)} vs peers
              </div>
            </div>
          </div>
        </div>
      ))}
      
      <div style={{ marginTop: '1rem', padding: '1rem', backgroundColor: '#f8f9fa', borderRadius: '5px' }}>
        <div style={{ fontSize: '0.8rem', color: '#666', marginBottom: '0.5rem' }}>
          <strong>Legend:</strong>
        </div>
        <div style={{ fontSize: '0.8rem', color: '#666' }}>
          • 80th+ percentile: Top performers<br/>
          • 60-79th percentile: Above average<br/>
          • 40-59th percentile: Average<br/>
          • 20-39th percentile: Below average<br/>
          • Below 20th percentile: Underperformers
        </div>
      </div>
    </div>
  );
};

export default PeerComparison;
