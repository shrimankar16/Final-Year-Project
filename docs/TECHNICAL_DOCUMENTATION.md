# 🔧 Technical Documentation - Scholarship Finder

## 📋 System Architecture

### Overview
The Scholarship Finder is a full-stack web application consisting of:
- **Frontend**: React 18 + TypeScript + Vite
- **Backend**: Flask (Python) REST API
- **ML Model**: TF-IDF based recommendation engine
- **Data**: 791 scholarships from 4 merged datasets

### Architecture Diagram
```
┌─────────────────────────────────────────────────────────┐
│                    Browser (Client)                      │
│  ┌───────────────────────────────────────────────────┐  │
│  │        React App (Port 5173)                      │  │
│  │  - TypeScript Components                           │  │
│  │  - Theme Context (Dark/Light)                     │  │
│  │  - CSS Modules with Flexbox                       │  │
│  └───────────────────────────────────────────────────┘  │
└──────────────────────┬──────────────────────────────────┘
                       │ HTTP/JSON
                       ↓
┌─────────────────────────────────────────────────────────┐
│              Flask Backend (Port 5000)                   │
│  ┌───────────────────────────────────────────────────┐  │
│  │  REST API Endpoints                                │  │
│  │  - /api/scholarships (GET)                         │  │
│  │  - /api/recommend (POST)                           │  │
│  │  - /api/scholarship/<id> (GET)                     │  │
│  │  - /api/stats (GET)                                │  │
│  └───────────────────────────────────────────────────┘  │
│  ┌───────────────────────────────────────────────────┐  │
│  │  ML Recommendation Engine                          │  │
│  │  - TF-IDF Vectorizer                               │  │
│  │  - Cosine Similarity Calculator                    │  │
│  │  - Profile Matcher                                 │  │
│  └───────────────────────────────────────────────────┘  │
└──────────────────────┬──────────────────────────────────┘
                       │
                       ↓
┌─────────────────────────────────────────────────────────┐
│                   Data Layer                             │
│  - master_scholarships_dataset.csv (791 records)        │
│  - scholarship_model.pkl (Trained ML model)             │
└─────────────────────────────────────────────────────────┘
```

---

## 🗂️ Project Structure

```
Final Year Project/
├── backend/
│   ├── app.py                          # Flask API server
│   └── requirements.txt                # Python dependencies
│
├── scholarship-finder-app/             # Vite React app
│   ├── src/
│   │   ├── components/                 # React components
│   │   │   ├── Header.tsx              # App header with nav
│   │   │   ├── SearchForm.tsx          # Filter/search form
│   │   │   ├── ScholarshipList.tsx     # Results container
│   │   │   ├── ScholarshipCard.tsx     # Individual card
│   │   │   └── Statistics.tsx          # Stats dashboard
│   │   ├── context/
│   │   │   └── ThemeContext.tsx        # Theme state management
│   │   ├── styles/                     # Component CSS
│   │   │   ├── Header.css
│   │   │   ├── SearchForm.css
│   │   │   ├── ScholarshipList.css
│   │   │   ├── ScholarshipCard.css
│   │   │   └── Statistics.css
│   │   ├── App.tsx                     # Root component
│   │   ├── App.css                     # Global styles + theme vars
│   │   ├── index.css                   # Reset styles
│   │   └── main.tsx                    # Entry point
│   ├── index.html                      # HTML template
│   ├── package.json                    # NPM dependencies
│   ├── tsconfig.json                   # TypeScript config
│   └── vite.config.ts                  # Vite config
│
├── DATA/                               # Source datasets
│   ├── separated_datasets/
│   │   ├── education_learning.csv      # 557 scholarships
│   │   └── education_social_welfare.csv # 75 scholarships
│   └── combined_scholarships.csv
│
├── build_master_dataset.py             # Dataset merger
├── train_scholarship_model.py          # ML trainer
├── master_scholarships_dataset.csv     # Merged dataset (791)
├── scholarship_model.pkl               # Trained model
├── Maharashtra_Scholarships_Dataset.csv # 31 scholarships
├── Scholors.csv                        # 128 scholarships
├── START_APPLICATION.bat               # Quick start script
├── README.md                           # Project overview
├── USER_GUIDE.md                       # User documentation
└── TECHNICAL_DOCUMENTATION.md          # This file
```

---

## 🎨 Frontend Architecture

### Technology Stack
- **React 18.3.1**: UI library
- **TypeScript 5.7.3**: Type safety
- **Vite 8.2.2**: Build tool & dev server
- **CSS3**: Styling with CSS variables for theming

### Component Hierarchy
```
App
├── ThemeProvider (Context)
│   ├── Header
│   │   ├── Logo
│   │   ├── Navigation (3 tabs)
│   │   └── ThemeToggle
│   │
│   ├── Main Content
│   │   ├── SearchForm (conditional based on view)
│   │   │   ├── Form inputs
│   │   │   └── Submit button
│   │   │
│   │   ├── ScholarshipList (conditional)
│   │   │   ├── ScholarshipCard (repeated)
│   │   │   └── Modal (detail view)
│   │   │
│   │   └── Statistics (conditional)
│   │       ├── Stat cards
│   │       └── Bar charts
│   │
│   └── Footer
```

### State Management
- **Theme State**: Context API with localStorage persistence
- **Component State**: React useState hooks
- **No Redux**: Simple state management with hooks

### Routing
- **No React Router**: Single-page with conditional rendering
- **View State**: Managed by `view` state in App component
- **3 Views**: 'recommend', 'search', 'stats'

### Styling Strategy

#### CSS Variables (Theme System)
```css
:root[data-theme='light'] {
  --bg-primary: #f5f7fa;
  --bg-secondary: #ffffff;
  --text-primary: #1a202c;
  --accent-primary: #4f46e5;
  /* ... more variables */
}

:root[data-theme='dark'] {
  --bg-primary: #0f172a;
  --bg-secondary: #1e293b;
  --text-primary: #f1f5f9;
  --accent-primary: #6366f1;
  /* ... more variables */
}
```

#### Flexbox Layout
All layouts use Flexbox for responsiveness:
- Header: `display: flex; justify-content: space-between;`
- Cards Grid: `display: grid; grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));`
- Forms: `display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));`

#### Responsive Breakpoints
- Mobile: `@media (max-width: 768px)`
- Tablet: `768px - 1024px` (handled by auto-fit/fill)
- Desktop: `1024px+`

### Animations & Transitions
- **Page Transitions**: `fadeIn` animation (0.5s)
- **Card Hover**: `translateY(-4px)` with shadow change
- **Theme Toggle**: `rotate(180deg)` on icon
- **Loading Spinner**: `spin` animation
- **Modal**: `slideUp` animation

---

## ⚙️ Backend Architecture

### Technology Stack
- **Flask 3.1.0**: Web framework
- **Flask-CORS 5.0.0**: Cross-origin support
- **Pandas 2.2.3**: Data manipulation
- **Scikit-learn 1.6.0**: ML library
- **NumPy 2.2.1**: Numerical computing

### API Endpoints

#### 1. Health Check
```http
GET /
Response: { status, message, total_scholarships }
```

#### 2. Get All Scholarships
```http
GET /api/scholarships?category=SC&state=Maharashtra&search=merit&limit=50
Response: { success, count, scholarships[] }
```

#### 3. Get Recommendations
```http
POST /api/recommend
Body: {
  category: "SC",
  income: 250000,
  qualification: "Graduation",
  state: "Maharashtra",
  limit: 20
}
Response: { success, count, userProfile, recommendations[] }
```

#### 4. Get Scholarship Detail
```http
GET /api/scholarship/<id>
Response: { success, scholarship{} }
```

#### 5. Get Statistics
```http
GET /api/stats
Response: { success, stats{} }
```

### Error Handling
```python
try:
    # API logic
except Exception as e:
    return jsonify({
        'success': False,
        'error': str(e)
    }), 500
```

### CORS Configuration
```python
CORS(app)  # Allows all origins for development
```

---

## 🤖 Machine Learning Model

### Algorithm: TF-IDF + Cosine Similarity

#### Training Process
```python
1. Load master dataset (791 scholarships)
2. Create combined features from:
   - Name, Description, Category, Qualification
   - Eligibility, Tags, Level, Type, State
3. Apply TF-IDF Vectorization:
   - max_features: 5000
   - ngram_range: (1, 2)
   - stop_words: 'english'
4. Generate TF-IDF matrix (791 × 5000)
5. Serialize model to scholarship_model.pkl
```

#### Prediction Process
```python
1. Receive user profile {category, income, qualification, state}
2. Create query string from profile
3. Transform query to TF-IDF vector
4. Calculate cosine similarity with all scholarships
5. Filter by income eligibility
6. Sort by similarity score
7. Return top N recommendations
```

### Model Performance
- **Training Time**: ~2 seconds
- **Inference Time**: <100ms per query
- **Memory**: ~15MB model size
- **Accuracy**: Content-based (no train/test split needed)

### Feature Engineering
```python
# Numeric features
Income_Numeric: int (extracted from income string)

# Categorical features (one-hot encoded)
Category_SC, Category_ST, Category_OBC, etc.
Level_SSC, Level_HSC, Level_Graduation, etc.

# Text features
combined_features: concatenation of all text fields
```

---

## 📊 Database Schema

### CSV Structure (master_scholarships_dataset.csv)

| Column | Type | Description |
|--------|------|-------------|
| ID | int | Unique identifier |
| Name | string | Scholarship name |
| Description | text | Detailed description |
| Category | string | Caste/category (SC, ST, OBC, etc.) |
| State | string | Applicable state |
| Qualification | string | Required education level |
| Income | string | Income criteria |
| Income_Numeric | int | Parsed income value |
| Benefit | text | Financial benefits |
| Eligibility | text | Eligibility criteria |
| Application_Process | text | How to apply |
| Application_Link | string | Portal URL |
| Documents | text | Required documents |
| Level | string | Central/State/District |
| Type | string | Government/Private |
| Provider | string | Issuing department |
| Tags | string | Keywords |
| Source | string | Original dataset |
| Maharashtra_Specific | int | 1 if MH-only, 0 otherwise |
| Category_* | int | Binary flags for categories |
| Level_* | int | Binary flags for education levels |

### Data Quality
- **Completeness**: 100% have Name and ID
- **Duplicates**: Removed (510 duplicates eliminated)
- **Missing Values**: Handled with empty strings
- **Normalization**: Text cleaned and standardized

---

## 🔒 Security Considerations

### Current Implementation (Development)
- ✅ CORS enabled for localhost
- ✅ No sensitive data exposed
- ✅ Input validation on frontend
- ⚠️ No authentication (public data)
- ⚠️ No rate limiting

### Production Recommendations
1. **Add Authentication**: JWT tokens for API access
2. **Rate Limiting**: Prevent API abuse
3. **Input Sanitization**: Server-side validation
4. **HTTPS**: Enable SSL/TLS
5. **Environment Variables**: For sensitive config
6. **CORS Restrictions**: Limit allowed origins
7. **API Keys**: For third-party integrations
8. **Logging**: Track API usage
9. **Error Handling**: Don't expose stack traces
10. **Database**: Move from CSV to PostgreSQL/MongoDB

---

## 🚀 Performance Optimization

### Frontend Optimizations
1. **Code Splitting**: Vite automatic chunking
2. **Lazy Loading**: Components loaded on demand
3. **CSS Optimization**: Scoped styles per component
4. **Asset Optimization**: SVG icons, no heavy images
5. **Caching**: Theme preference in localStorage

### Backend Optimizations
1. **Model Caching**: Load model once at startup
2. **DataFrame Operations**: Vectorized pandas ops
3. **JSON Serialization**: Efficient data conversion
4. **CORS Preflighting**: Minimal overhead
5. **Gunicorn**: Multi-worker WSGI server (production)

### Potential Improvements
1. **Redis Caching**: Cache frequent queries
2. **CDN**: Serve static assets
3. **Database Indexing**: If moving to SQL
4. **API Pagination**: For large result sets
5. **Compression**: Gzip responses
6. **WebSocket**: Real-time updates (if needed)

---

## 🧪 Testing Strategy

### Manual Testing Checklist

#### Frontend Tests
- [ ] Theme toggle works (both directions)
- [ ] Theme persists after refresh
- [ ] All 3 navigation tabs work
- [ ] Recommend form validation
- [ ] Search form filters work
- [ ] Card click opens modal
- [ ] Modal close button works
- [ ] External links open correctly
- [ ] Responsive on mobile (768px)
- [ ] Responsive on tablet (1024px)
- [ ] Loading spinner shows
- [ ] Empty state displays correctly
- [ ] Statistics charts animate

#### Backend Tests
```bash
# Health check
curl http://localhost:5000/

# Get all scholarships
curl http://localhost:5000/api/scholarships?limit=5

# Get recommendations
curl -X POST http://localhost:5000/api/recommend \
  -H "Content-Type: application/json" \
  -d '{"category":"SC","income":250000,"qualification":"Graduation","state":"Maharashtra"}'

# Get statistics
curl http://localhost:5000/api/stats

# Get specific scholarship
curl http://localhost:5000/api/scholarship/1
```

#### Integration Tests
- [ ] Frontend connects to backend
- [ ] API responses parsed correctly
- [ ] Error handling displays messages
- [ ] CORS headers present
- [ ] Data flows end-to-end

### Automated Testing (Recommended)

#### Frontend (Vitest + React Testing Library)
```bash
npm install -D vitest @testing-library/react
```

#### Backend (Pytest)
```bash
pip install pytest pytest-flask
```

---

## 📦 Deployment Guide

### Frontend Deployment (Vercel/Netlify)

1. **Build for Production**
```bash
cd scholarship-finder-app
npm run build
```

2. **Deploy to Vercel**
```bash
npm install -g vercel
vercel deploy
```

3. **Environment Variables**
```
VITE_API_URL=https://your-backend.com
```

### Backend Deployment (Heroku/Railway)

1. **Create Procfile**
```
web: gunicorn backend.app:app
```

2. **Install Gunicorn**
```bash
pip install gunicorn
pip freeze > requirements.txt
```

3. **Deploy to Heroku**
```bash
heroku create scholarship-finder-api
git push heroku main
```

4. **Environment Variables**
```
FLASK_ENV=production
PORT=5000
```

### Database Migration (Production)
Consider migrating from CSV to:
- **PostgreSQL**: Structured data, ACID compliance
- **MongoDB**: Flexible schema, fast reads
- **Supabase**: PostgreSQL with built-in API

---

## 🔧 Development Setup

### Prerequisites
```bash
# Check versions
python --version  # 3.8+
node --version    # 18+
npm --version     # 9+
```

### Installation Steps

1. **Clone Repository**
```bash
cd "c:\Users\Shrijay\Desktop\Final Year Project"
```

2. **Backend Setup**
```bash
pip install -r backend/requirements.txt
python build_master_dataset.py
python train_scholarship_model.py
```

3. **Frontend Setup**
```bash
cd scholarship-finder-app
npm install
```

4. **Start Development**
```bash
# Terminal 1: Backend
cd backend
python app.py

# Terminal 2: Frontend
cd scholarship-finder-app
npm run dev
```

---

## 📚 Dependencies

### Frontend (package.json)
```json
{
  "dependencies": {
    "react": "^18.3.1",
    "react-dom": "^18.3.1"
  },
  "devDependencies": {
    "@vitejs/plugin-react": "^4.3.4",
    "typescript": "^5.7.3",
    "vite": "^8.2.2"
  }
}
```

### Backend (requirements.txt)
```
flask==3.1.0
flask-cors==5.0.0
pandas==2.2.3
scikit-learn==1.6.0
numpy==2.2.1
```

---

## 🐛 Known Issues & Limitations

### Current Limitations
1. **No Authentication**: Anyone can access the API
2. **CSV Database**: Not scalable for large datasets
3. **No Persistence**: No user accounts or saved searches
4. **Static Dataset**: Manual update required for new scholarships
5. **Basic Search**: No fuzzy matching or typo tolerance
6. **No Analytics**: No tracking of user behavior
7. **English Only**: No multi-language support

### Future Enhancements
1. ✨ User authentication and profiles
2. ✨ Save favorite scholarships
3. ✨ Application tracking dashboard
4. ✨ Email notifications for new scholarships
5. ✨ Advanced filters (deadline, benefit amount)
6. ✨ ML model improvements (collaborative filtering)
7. ✨ Mobile app (React Native)
8. ✨ Admin panel for data management
9. ✨ Social sharing features
10. ✨ Multi-language support

---

## 📝 Code Standards

### TypeScript/React
- Use functional components with hooks
- Type all props and state
- Use meaningful variable names
- Comment complex logic
- Follow React best practices

### Python
- PEP 8 compliance
- Type hints where applicable
- Docstrings for functions
- Error handling with try-except
- Use f-strings for formatting

### CSS
- Use CSS variables for theming
- Mobile-first approach
- Flexbox for layouts
- Semantic class names
- Avoid inline styles

---

## 📞 Support & Contribution

### Reporting Issues
1. Check existing issues
2. Provide reproduction steps
3. Include screenshots if UI issue
4. Specify browser/OS version

### Contributing
1. Fork the repository
2. Create feature branch
3. Follow code standards
4. Test thoroughly
5. Submit pull request

---

**Last Updated**: September 8, 2026
**Version**: 1.0.0
**Maintainer**: Shrijay

*Built with 💙 for students across India*
