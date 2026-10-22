import { useState, useEffect } from 'react';
import '../styles/Statistics.css';

interface Stats {
  total_scholarships: number;
  by_category: { [key: string]: number };
  by_state: { [key: string]: number };
  by_type: { [key: string]: number };
  maharashtra_specific: number;
  all_india: number;
}

function Statistics() {
  const [stats, setStats] = useState<Stats | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchStats();
  }, []);

  const fetchStats = async () => {
    try {
      const response = await fetch('http://localhost:5000/api/stats');
      const data = await response.json();
      if (data.success) {
        setStats(data.stats);
      } else {
        setError('Failed to load statistics.');
      }
    } catch {
      setError('Could not reach the server. Make sure the backend is running.');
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

  if (error || !stats) {
    return (
      <div className="empty-state">
        <p>{error ?? 'Unable to load statistics.'}</p>
        <button className="retry-btn" onClick={fetchStats}>Retry</button>
      </div>
    );
  }

  return (
    <div className="statistics-container">
      <h2>Scholarship Database</h2>

      <div className="stats-grid">
        <div className="stat-card highlight">
          <div className="stat-content">
            <h3>{stats.total_scholarships.toLocaleString()}</h3>
            <p>Total Scholarships</p>
          </div>
        </div>

        <div className="stat-card">
          <div className="stat-content">
            <h3>{stats.all_india.toLocaleString()}</h3>
            <p>All India</p>
          </div>
        </div>

        <div className="stat-card">
          <div className="stat-content">
            <h3>{stats.maharashtra_specific.toLocaleString()}</h3>
            <p>Maharashtra Specific</p>
          </div>
        </div>
      </div>

      <div className="stats-section">
        <h3>By Type</h3>
        <div className="stats-bars">
          {Object.entries(stats.by_type).map(([type, count]) => (
            <div key={type} className="stat-bar">
              <span className="bar-label">{type || 'Not Specified'}</span>
              <div className="bar-container">
                <div
                  className="bar-fill"
                  style={{ width: `${(count / stats.total_scholarships) * 100}%` }}
                />
              </div>
              <span className="bar-value">{count}</span>
            </div>
          ))}
        </div>
      </div>

      <div className="stats-section">
        <h3>Top Categories</h3>
        <div className="stats-bars">
          {Object.entries(stats.by_category)
            .slice(0, 8)
            .map(([category, count]) => (
              <div key={category} className="stat-bar">
                <span className="bar-label">{category || 'Not Specified'}</span>
                <div className="bar-container">
                  <div
                    className="bar-fill"
                    style={{ width: `${(count / stats.total_scholarships) * 100}%` }}
                  />
                </div>
                <span className="bar-value">{count}</span>
              </div>
            ))}
        </div>
      </div>

      <div className="stats-section">
        <h3>Top States</h3>
        <div className="stats-bars">
          {Object.entries(stats.by_state)
            .slice(0, 8)
            .map(([state, count]) => (
              <div key={state} className="stat-bar">
                <span className="bar-label">{state}</span>
                <div className="bar-container">
                  <div
                    className="bar-fill"
                    style={{ width: `${(count / stats.total_scholarships) * 100}%` }}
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
