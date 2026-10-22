# Scholarship Finder - AI-Powered Recommendation System

> A professional full-stack web application that helps students discover suitable scholarships using machine learning recommendations.

## Features

- **AI-Powered Recommendations** - TF-IDF and cosine similarity model provides personalised scholarship matches
- **Advanced Search & Filtering** - Search by category, state, qualification, income level, and keywords
- **Dark/Light Theme** - Clean professional interface with user preference persistence
- **Fully Responsive** - Works on mobile, tablet, and desktop
- **Statistics Dashboard** - Interactive visualisations of scholarship data
- **Fast Performance** - Sub-100ms API responses

## Quick Start

### Prerequisites
- Python 3.8+
- Node.js 18+
- npm 9+

### One-Click Launch (Windows)
```bash
START_APPLICATION.bat
```

The script will:
1. Install all dependencies
2. Start backend server on port 5000
3. Start frontend server on port 5173
4. Open browser automatically

### Manual Setup
```bash
# Install backend dependencies
cd backend
pip install -r requirements.txt

# Install frontend dependencies
cd ../scholarship-finder-app
npm install

# Start backend (Terminal 1)
cd backend
python app.py

# Start frontend (Terminal 2)
cd scholarship-finder-app
npm run dev
```

Visit **http://localhost:5173**

## Project Structure

```
scholarship-finder/
├── backend/                           # Flask REST API
│   ├── app.py                        # API server with 5 endpoints
│   ├── requirements.txt              # Python dependencies
│   ├── test_api.py                   # API tests
│   └── test_backend.py               # Backend tests
│
├── scholarship-finder-app/           # React + TypeScript frontend
│   ├── src/
│   │   ├── components/              # React components (7 files)
│   │   ├── context/                 # Theme context
│   │   ├── styles/                  # Component CSS
│   │   └── App.tsx                  # Main app
│   └── package.json
│
├── data/                             # Dataset and ML model
│   ├── master_scholarships_dataset.csv  # 791 scholarships
│   └── scholarship_model.pkl        # Trained ML model
│
├── scripts/                          # Utility scripts
│   ├── train_scholarship_model.py   # Model training
│   └── build_master_dataset.py      # Dataset processing
│
├── docs/                             # Documentation
│   ├── QUICKSTART.md
│   ├── USER_GUIDE.md
│   ├── TECHNICAL_DOCUMENTATION.md
│   └── [other docs]
│
└── archive/                          # Archived files
```

## Technology Stack

**Backend:**
- Python 3.14
- Flask (REST API)
- Pandas (data processing)
- Scikit-learn (ML model)

**Frontend:**
- React 18
- TypeScript
- Vite (build tool)
- CSS3 (theme system)

**Data:**
- 791 unique scholarships
- TF-IDF vectoriser with 5000 features
- Cosine similarity for recommendations

## API Endpoints

```
GET  /                         Health check
GET  /api/scholarships         Get all scholarships with filters
POST /api/recommend            Get personalised recommendations
GET  /api/scholarship/<id>     Get scholarship details
GET  /api/stats                Get database statistics
```

## Development

### Train ML Model
```bash
cd scripts
python train_scholarship_model.py
```

### Build Frontend
```bash
cd scholarship-finder-app
npm run build
```

### Run Tests
```bash
# Backend tests
cd backend
python test_backend.py

# Frontend (if tests exist)
cd scholarship-finder-app
npm test
```

## Documentation

Full documentation available in the `/docs` folder:
- [Quick Start Guide](docs/QUICKSTART.md)
- [User Guide](docs/USER_GUIDE.md)
- [Technical Documentation](docs/TECHNICAL_DOCUMENTATION.md)
- [Project Summary](docs/PROJECT_SUMMARY.md)

## Project Statistics

- **791 scholarships** from merged datasets
- **5.4 MB trained model** (TF-IDF + cosine similarity)
- **7 React components** with TypeScript
- **5 REST API endpoints** with Flask
- **Sub-100ms response time** for recommendations
- **100% responsive design**

## License

MIT License - see LICENSE file for details

## Support

For issues, questions, or contributions, refer to the documentation in `/docs`.
