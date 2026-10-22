import { useState } from 'react';
import { ThemeProvider } from './context/ThemeContext';
import Header from './components/Header';
import SearchForm from './components/SearchForm';
import ScholarshipList from './components/ScholarshipList';
import Statistics from './components/Statistics';
import './App.css';

interface Scholarship {
  id: number;
  name: string;
  description: string;
  category: string;
  state: string;
  qualification: string;
  income: string;
  benefit: string;
  eligibility: string;
  applicationLink: string;
  type: string;
  provider: string;
  tags: string;
  score?: number;
}

function App() {
  const [scholarships, setScholarships] = useState<Scholarship[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [view, setView] = useState<'search' | 'recommend' | 'stats'>('recommend');

  const handleSearch = async (filters: any) => {
    setLoading(true);
    setError(null);
    try {
      const response = await fetch(
        'http://localhost:5000/api/scholarships?' + new URLSearchParams(filters)
      );
      const data = await response.json();
      if (data.success) {
        setScholarships(data.scholarships);
      } else {
        setError(data.error ?? 'The server returned an error.');
      }
    } catch {
      setError('Could not reach the server. Make sure the backend is running on port 5000.');
    } finally {
      setLoading(false);
    }
  };

  const handleRecommend = async (profile: any) => {
    setLoading(true);
    setError(null);
    try {
      const response = await fetch('http://localhost:5000/api/recommend', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(profile),
      });
      const data = await response.json();
      if (data.success) {
        setScholarships(data.recommendations);
      } else {
        setError(data.error ?? 'The server returned an error.');
      }
    } catch {
      setError('Could not reach the server. Make sure the backend is running on port 5000.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <ThemeProvider>
      <div className="app">
        <Header view={view} setView={setView} />

        <main className="main-content">
          {view === 'stats' ? (
            <Statistics />
          ) : (
            <>
              <SearchForm
                onSearch={handleSearch}
                onRecommend={handleRecommend}
                mode={view}
              />

              {loading ? (
                <div className="loading-container">
                  <div className="loading-spinner"></div>
                  <p>Searching...</p>
                </div>
              ) : error ? (
                <div className="error-state">
                  <p>{error}</p>
                </div>
              ) : (
                <ScholarshipList scholarships={scholarships} />
              )}
            </>
          )}
        </main>

        <footer className="footer">
          <p>© 2026 Scholarship Finder</p>
        </footer>
      </div>
    </ThemeProvider>
  );
}

export default App;
