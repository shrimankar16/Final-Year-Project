import { useState } from 'react';
import '../styles/SearchForm.css';

interface SearchFormProps {
  onSearch: (filters: any) => void;
  onRecommend: (profile: any) => void;
  mode: 'search' | 'recommend';
}

function SearchForm({ onSearch, onRecommend, mode }: SearchFormProps) {
  const [formData, setFormData] = useState({
    category: 'all',
    state: 'All India',
    qualification: '',
    income: '',
    search: '',
  });

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();

    if (mode === 'recommend') {
      onRecommend({
        category: formData.category,
        state: formData.state,
        qualification: formData.qualification,
        income: formData.income ? parseInt(formData.income) : 0,
        limit: 20,
      });
    } else {
      onSearch({
        category: formData.category !== 'all' ? formData.category : '',
        state: formData.state !== 'All India' ? formData.state : '',
        search: formData.search,
        limit: 50,
      });
    }
  };

  return (
    <div className="search-form-container">
      <div className="form-header">
        <h2>
          {mode === 'recommend'
            ? 'Get Personalised Recommendations'
            : 'Search Scholarships'}
        </h2>
        <p>
          {mode === 'recommend'
            ? 'Enter your details to find scholarships matched to your profile.'
            : 'Filter through the scholarship database by category, state, or keyword.'}
        </p>
      </div>

      <form onSubmit={handleSubmit} className="search-form">
        <div className="form-grid">
          <div className="form-group">
            <label htmlFor="category">Category</label>
            <select
              id="category"
              name="category"
              value={formData.category}
              onChange={handleChange}
              required
            >
              <option value="all">All Categories</option>
              <option value="SC">SC (Scheduled Caste)</option>
              <option value="ST">ST (Scheduled Tribe)</option>
              <option value="OBC">OBC (Other Backward Class)</option>
              <option value="EBC">EBC (Economically Backward Class)</option>
              <option value="VJNT">VJNT</option>
              <option value="SBC">SBC (Special Backward Class)</option>
              <option value="Minority">Minority</option>
              <option value="Open">Open / General</option>
            </select>
          </div>

          <div className="form-group">
            <label htmlFor="state">State</label>
            <select
              id="state"
              name="state"
              value={formData.state}
              onChange={handleChange}
              required
            >
              <option value="All India">All India</option>
              <option value="Maharashtra">Maharashtra</option>
              <option value="Gujarat">Gujarat</option>
              <option value="Karnataka">Karnataka</option>
              <option value="Tamil Nadu">Tamil Nadu</option>
              <option value="Delhi">Delhi</option>
            </select>
          </div>

          {mode === 'recommend' && (
            <>
              <div className="form-group">
                <label htmlFor="qualification">Qualification</label>
                <select
                  id="qualification"
                  name="qualification"
                  value={formData.qualification}
                  onChange={handleChange}
                  required
                >
                  <option value="">Select Qualification</option>
                  <option value="SSC">SSC (10th)</option>
                  <option value="HSC">HSC (12th)</option>
                  <option value="FYJC">FYJC (11th–12th)</option>
                  <option value="Graduation">Graduation</option>
                  <option value="Post-graduation">Post-Graduation</option>
                  <option value="Professional">Professional Courses</option>
                  <option value="Engineering">Engineering</option>
                  <option value="Medical">Medical</option>
                </select>
              </div>

              <div className="form-group">
                <label htmlFor="income">Annual Family Income (INR)</label>
                <input
                  type="number"
                  id="income"
                  name="income"
                  value={formData.income}
                  onChange={handleChange}
                  placeholder="e.g. 250000"
                  min="0"
                  required
                />
              </div>
            </>
          )}

          {mode === 'search' && (
            <div className="form-group full-width">
              <label htmlFor="search">Keywords</label>
              <input
                type="text"
                id="search"
                name="search"
                value={formData.search}
                onChange={handleChange}
                placeholder="e.g. merit, engineering, post-matric"
              />
            </div>
          )}
        </div>

        <button type="submit" className="submit-btn">
          {mode === 'recommend' ? 'Find Scholarships' : 'Search'}
        </button>
      </form>
    </div>
  );
}

export default SearchForm;
