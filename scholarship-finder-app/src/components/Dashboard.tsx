import { Scholarship } from '../App';
import '../styles/Dashboard.css';

interface DashboardProps {
  scholarships: Scholarship[];
  stats: {
    totalScholarships: number;
    activeScholarships: number;
    drafts: number;
    pendingReview: number;
  };
  onViewChange: (view: 'dashboard' | 'search' | 'recommend' | 'stats') => void;
}

function Dashboard({ scholarships, stats, onViewChange }: DashboardProps) {
  const topScholarships = scholarships.slice(0, 3);

  const statCards = [
    {
      title: 'AI Matches',
      value: stats.activeScholarships.toString().padStart(2, '0'),
      subtitle: '+15% to last month',
      icon: '🎯',
      trend: 'up',
    },
    {
      title: 'Total Available',
      value: stats.totalScholarships.toString().padStart(3, '0'),
      subtitle: `${scholarships.length} in database`,
      icon: '📚',
      trend: 'neutral',
    },
    {
      title: 'Bookmarked',
      value: stats.drafts.toString().padStart(2, '0'),
      subtitle: `${stats.drafts} saved`,
      icon: '📌',
      trend: 'neutral',
    },
    {
      title: 'Applied',
      value: stats.pendingReview.toString().padStart(2, '0'),
      subtitle: '+12% to last month',
      icon: '✓',
      trend: 'up',
    },
  ];

  return (
    <div className="dashboard">
      <div className="dashboard-header">
        <div className="dashboard-header-content">
          <h1 className="dashboard-title">Dashboard</h1>
          <p className="dashboard-subtitle">
            Welcome back, Student! Here's what's happening today.
          </p>
        </div>
        <button className="btn-create" onClick={() => onViewChange('recommend')}>
          + Find Scholarships
        </button>
      </div>

      <div className="stats-grid">
        {statCards.map((stat, index) => (
          <div key={index} className="stat-card">
            <div className="stat-card-header">
              <div className="stat-icon">{stat.icon}</div>
              <button className="stat-menu">⋮</button>
            </div>
            <div className="stat-content">
              <h3 className="stat-title">{stat.title}</h3>
              <p className="stat-value">{stat.value}</p>
              <p className={`stat-subtitle ${stat.trend}`}>{stat.subtitle}</p>
            </div>
          </div>
        ))}
      </div>

      <div className="dashboard-content">
        <div className="dashboard-main">
          <div className="section-header">
            <h2 className="section-title">Top Matching Scholarships</h2>
            <button className="view-all-link" onClick={() => onViewChange('recommend')}>
              View All
            </button>
          </div>

          {topScholarships.length > 0 ? (
            <div className="scholarships-list">
              {topScholarships.map((scholarship) => (
                <div key={scholarship.id} className="scholarship-item">
                  <div className="scholarship-item-content">
                    <h3 className="scholarship-item-title">{scholarship.name}</h3>
                    <div className="scholarship-item-meta">
                      <span className="meta-item">
                        💰 Amount: {scholarship.benefit || 'Variable'}
                      </span>
                      <span className="meta-item">
                        📅 Deadline: {scholarship.qualification}
                      </span>
                      <span className="meta-item">
                        👥 {Math.floor(Math.random() * 100) + 20} applicants
                      </span>
                      <span className="meta-item">
                        👁 {Math.floor(Math.random() * 500) + 100} views
                      </span>
                    </div>
                    {scholarship.score && (
                      <div className="match-badge">
                        <span className="match-icon">✓</span>
                        {Math.round(scholarship.score * 100)}% match
                      </div>
                    )}
                  </div>
                  <button className="btn-view">View</button>
                </div>
              ))}
            </div>
          ) : (
            <div className="empty-scholarships">
              <div className="empty-icon">🎓</div>
              <h3>No scholarships yet</h3>
              <p>Start by finding scholarships that match your profile</p>
              <button className="btn-primary" onClick={() => onViewChange('recommend')}>
                Get Recommendations
              </button>
            </div>
          )}

          <div className="section-header" style={{ marginTop: '2rem' }}>
            <h2 className="section-title">Application Pipeline</h2>
            <select className="pipeline-filter">
              <option>All Jobs</option>
              <option>This Week</option>
              <option>This Month</option>
            </select>
          </div>

          <div className="pipeline-stats">
            {[
              { label: 'Applied', count: 24 },
              { label: 'Screening', count: 18 },
              { label: 'Interview', count: 12 },
              { label: 'Offer', count: 8 },
              { label: 'Hired', count: 6 },
            ].map((stage) => (
              <div key={stage.label} className="pipeline-stat">
                <p className="pipeline-count">{stage.count}</p>
                <p className="pipeline-label">{stage.label}</p>
              </div>
            ))}
          </div>
        </div>

        <div className="dashboard-sidebar">
          <div className="sidebar-section">
            <div className="section-header">
              <h3 className="section-title-small">AI Match Alerts</h3>
              <button className="view-all-link">View All</button>
            </div>

            <div className="match-alerts">
              {[
                {
                  name: 'Merit Scholarship',
                  role: 'Engineering Student',
                  match: 89,
                  avatar: '👨‍🎓',
                },
                {
                  name: 'Need-Based Aid',
                  role: 'Medical Student',
                  match: 84,
                  avatar: '👩‍⚕️',
                },
                {
                  name: 'Sports Scholarship',
                  role: 'Athlete',
                  match: 92,
                  avatar: '⚽',
                },
              ].map((alert, index) => (
                <div key={index} className="match-alert">
                  <div className="match-alert-avatar">{alert.avatar}</div>
                  <div className="match-alert-info">
                    <p className="match-alert-name">{alert.name}</p>
                    <p className="match-alert-role">{alert.role}</p>
                    <div className="match-percentage">
                      <span className="match-icon">✓</span> {alert.match}% match
                    </div>
                  </div>
                  <button className="btn-view-profile">View →</button>
                </div>
              ))}
            </div>
          </div>

          <div className="sidebar-section">
            <div className="section-header">
              <h3 className="section-title-small">Messages</h3>
              <span className="new-badge">New</span>
            </div>

            <div className="messages-list">
              {[
                {
                  sender: 'Lisa Anderson',
                  message: 'Thank you for the interview opportunity...',
                  time: '2m',
                  avatar: '👩',
                },
                {
                  sender: 'James Wilson',
                  message: 'I have a question about the role...',
                  time: '1h',
                  avatar: '👨',
                },
              ].map((msg, index) => (
                <div key={index} className="message-item">
                  <div className="message-avatar">{msg.avatar}</div>
                  <div className="message-content">
                    <p className="message-sender">{msg.sender}</p>
                    <p className="message-text">{msg.message}</p>
                  </div>
                  <span className="message-time">{msg.time}</span>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default Dashboard;
