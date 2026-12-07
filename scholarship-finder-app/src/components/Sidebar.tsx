import '../styles/Sidebar.css';

interface SidebarProps {
  activeView: string;
  setView: (view: 'dashboard' | 'search' | 'recommend' | 'stats') => void;
}

function Sidebar({ activeView, setView }: SidebarProps) {
  const menuItems = [
    {
      id: 'dashboard',
      icon: '🏠',
      label: 'Dashboard',
      badge: null,
    },
    {
      id: 'search',
      icon: '🔍',
      label: 'Search',
      badge: null,
    },
    {
      id: 'recommend',
      icon: '🎯',
      label: 'AI Recommendations',
      badge: null,
    },
    {
      id: 'stats',
      icon: '📊',
      label: 'Analytics',
      badge: null,
    },
  ];

  return (
    <aside className="sidebar">
      <div className="sidebar-header">
        <h1 className="sidebar-logo">
          <span className="logo-hire">Scholar</span>
          <span className="logo-path">Path</span>
        </h1>
      </div>

      <nav className="sidebar-nav">
        {menuItems.map((item) => (
          <button
            key={item.id}
            className={`sidebar-nav-item ${activeView === item.id ? 'active' : ''}`}
            onClick={() => setView(item.id as any)}
          >
            <span className="nav-icon">{item.icon}</span>
            <span className="nav-label">{item.label}</span>
            {item.badge && <span className="nav-badge">{item.badge}</span>}
          </button>
        ))}
      </nav>

      <div className="sidebar-footer">
        <div className="user-profile">
          <div className="user-avatar">👤</div>
          <div className="user-info">
            <p className="user-name">Student User</p>
            <p className="user-role">Scholar</p>
          </div>
        </div>
      </div>
    </aside>
  );
}

export default Sidebar;
