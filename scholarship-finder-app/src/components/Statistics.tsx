import { useState, useEffect } from 'react';
import '../styles/Statistics.css';

interface Stats {
  total: number;
  byCategory: { [key: string]: number };
  byState: { [key: string]: number };
  byType: { [key: string]: number };
  maharashtraSpecific: number;
  allIndia: number;
}

function Statistics() {
  const [stats, setStats] = useState<Stats | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchStats();
  }, []);

  const fetchStats = async () => {
    try {
      const response = await fetch('http://localhost:5000/api/stats');
      const data = await response.json();
      if (data.success) {
        setStats(data.stats);
      }
    } catch (error) {
      console.error('Error fetching statistics:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="loading-container">
        <div className="loading-spinner"></div>
        <p>Loading statistics...</p>
      </div>
    );
  }

  if (!stats) {
    return (
      <div className="empty-state">
        <p>Unable to load statistics</p>
      </div>
    );
  }

  return (
    <div className="statistics-container">
      <h2>📊 Scholarship Database Statistics</h2>
      
      <div className="stats-grid">
        <div className="stat-card highlight">
          <div className="stat-icon">🎓</div>
          <div className="stat-content">
            <h3>{stats.total}</h3>
            <p>Total Scholarships</p>
          </div>
        </div>

        <div className="stat-card">
          <div className="stat-icon">🇮🇳</div>
          <div className="stat-content">
            <h3>{stats.allIndia}</h3>
            <p>All India Scholarships</p>
          </div>
        </div>

        <div className="stat-card">
          <div className="stat-icon">📍</div>
          <div className="stat-content">
            <h3>{stats.maharashtraSpecific}</h3>
            <p>Maharashtra Specific</p>
          </div>
        </div>
      </div>

      <div className="stats-section">
        <h3>📚 By Type</h3>
        <div className="stats-bars">
          {Object.entries(stats.byType).map(([type, count]) => (
            <div key={type} className="stat-bar">
              <span className="bar-label">{type}</span>
              <div className="bar-container">
                <div
                  className="bar-fill"
                  style={{ width: `${(count / stats.total) * 100}%` }}
                />
              </div>
              <span className="bar-value">{count}</span>
            </div>
          ))}
        </div>
      </div>

      <div className="stats-section">
        <h3>🎯 Top Categories</h3>
        <div className="stats-bars">
          {Object.entries(stats.byCategory)
            .slice(0, 8)
            .map(([category, count]) => (
              <div key={category} className="stat-bar">
                <span className="bar-label">{category || 'Not Specified'}</span>
                <div className="bar-container">
                  <div
                    className="bar-fill"
                    style={{ width: `${(count / stats.total) * 100}%` }}
                  />
                </div>
                <span className="bar-value">{count}</span>
              </div>
            ))}
        </div>
      </div>

      <div className="stats-section">
        <h3>📍 Top States</h3>
        <div className="stats-bars">
          {Object.entries(stats.byState)
            .slice(0, 8)
            .map(([state, count]) => (
              <div key={state} className="stat-bar">
                <span className="bar-label">{state}</span>
                <div className="bar-container">
                  <div
                    className="bar-fill"
                    style={{ width: `${(count / stats.total) * 100}%` }}
                  />
                </div>
                <span className="bar-value">{count}</span>
              </div>
            ))}
        </div>
      </div>
    </div>
  );
}

export default Statistics;
