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
          <span className="logo-mark">SF</span>
          <h1>Scholarship Finder</h1>
        </div>

        <nav className="navigation" aria-label="Main navigation">
          <button
            className={`nav-btn ${view === 'recommend' ? 'active' : ''}`}
            onClick={() => setView('recommend')}
          >
            Recommend
          </button>
          <button
            className={`nav-btn ${view === 'search' ? 'active' : ''}`}
            onClick={() => setView('search')}
          >
            Search
          </button>
          <button
            className={`nav-btn ${view === 'stats' ? 'active' : ''}`}
            onClick={() => setView('stats')}
          >
            Statistics
          </button>
        </nav>

        <button
          className="theme-toggle"
          onClick={toggleTheme}
          aria-label={theme === 'light' ? 'Switch to dark mode' : 'Switch to light mode'}
        >
          {theme === 'light' ? 'Dark' : 'Light'}
        </button>
      </div>
    </header>
  );
}

export default Header;
