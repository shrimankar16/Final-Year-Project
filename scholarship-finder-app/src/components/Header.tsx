import { useTheme } from '../context/ThemeContext';
import '../styles/Header.css';

interface HeaderProps {
  view: 'search' | 'recommend' | 'stats';
  setView: (view: 'search' | 'recommend' | 'stats') => void;
}

function Header({ view, setView }: HeaderProps) {
  const { theme, toggleTheme } = useTheme();

  return (
    <header className="header">
      <div className="header-content">
        <div className="logo">
          <span className="logo-icon">🎓</span>
          <h1>Scholarship Finder</h1>
        </div>

        <nav className="navigation">
          <button
            className={`nav-btn ${view === 'recommend' ? 'active' : ''}`}
            onClick={() => setView('recommend')}
          >
            🎯 Recommend
          </button>
          <button
            className={`nav-btn ${view === 'search' ? 'active' : ''}`}
            onClick={() => setView('search')}
          >
            🔍 Search
          </button>
          <button
            className={`nav-btn ${view === 'stats' ? 'active' : ''}`}
            onClick={() => setView('stats')}
          >
            📊 Statistics
          </button>
        </nav>

        <button className="theme-toggle" onClick={toggleTheme} aria-label="Toggle theme">
          {theme === 'light' ? '🌙' : '☀️'}
        </button>
      </div>
    </header>
  );
}

export default Header;
