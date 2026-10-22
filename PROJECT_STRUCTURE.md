# Project Structure

```
scholarship-finder/
├── backend/                           # Flask API Server
│   ├── app.py                        # Main API application
│   ├── requirements.txt              # Python dependencies
│   ├── test_api.py                   # API endpoint tests
│   └── test_backend.py               # Backend functionality tests
│
├── scholarship-finder-app/           # React Frontend Application
│   ├── public/                       # Static assets
│   ├── src/
│   │   ├── components/              # React components
│   │   │   ├── Header.tsx
│   │   │   ├── SearchForm.tsx
│   │   │   ├── ScholarshipCard.tsx
│   │   │   ├── ScholarshipList.tsx
│   │   │   └── Statistics.tsx
│   │   ├── context/
│   │   │   └── ThemeContext.tsx     # Theme management
│   │   ├── styles/                  # Component CSS files
│   │   ├── App.tsx                  # Main app component
│   │   ├── App.css                  # Global styles & theme tokens
│   │   ├── main.tsx                 # App entry point
│   │   └── index.css                # Base reset styles
│   ├── index.html
│   ├── package.json                 # NPM dependencies
│   ├── tsconfig.json                # TypeScript configuration
│   └── vite.config.ts               # Vite build configuration
│
├── scripts/                          # ML Training Scripts
│   ├── train_scholarship_model.py   # Train recommendation model
│   └── build_master_dataset.py      # Build master dataset (if needed)
│
├── data/                             # Data Files
│   ├── master_scholarships_dataset.csv  # Complete scholarship database
│   └── scholarship_model.pkl        # Trained ML model
│
├── docs/                             # Documentation
│   ├── README.md                    # Documentation index
│   ├── QUICKSTART.md                # Quick start guide
│   ├── USER_GUIDE.md                # End user guide
│   ├── TECHNICAL_DOCUMENTATION.md   # Developer documentation
│   ├── PROJECT_SUMMARY.md           # Project overview
│   ├── TROUBLESHOOTING.md           # Common issues & fixes
│   ├── LITERATURE_SURVEY_AND_TECHNICAL_DETAILS.md
│   ├── PROBLEM_STATEMENT.md         # Original problem statement
│   ├── RESEARCH_PAPER_FINAL.md      # Final research paper
│   └── [other documentation files]
│
├── archive/                          # Archived Files
│   └── [old drafts and deprecated files]
│
├── .git/                             # Git repository
├── .gitignore                        # Git ignore rules
├── README.md                         # Main project README
├── START_APPLICATION.bat             # One-click launch (frontend + backend)
├── START_BACKEND_ONLY.bat           # Launch backend only
└── RUN_BACKEND.bat                  # Alternative backend launcher
```

## Key Directories

### `/backend`
Flask REST API that serves scholarship data and ML recommendations.
- **Port:** 5000
- **Tech:** Python, Flask, Pandas, Scikit-learn

### `/scholarship-finder-app`
Modern React SPA with TypeScript, built with Vite.
- **Port:** 5173 (dev), configurable for production
- **Tech:** React 18, TypeScript, Vite

### `/data`
Contains the scholarship dataset (CSV) and trained machine learning model (pickle).

### `/scripts`
Python scripts for training the ML model and processing datasets.

### `/docs`
All project documentation, guides, and research papers.

### `/archive`
Deprecated files, old drafts, and historical artifacts.

## Quick Commands

```bash
# Start everything
START_APPLICATION.bat

# Start backend only
START_BACKEND_ONLY.bat

# Train ML model
cd scripts
python train_scholarship_model.py

# Frontend development
cd scholarship-finder-app
npm run dev

# Build frontend for production
cd scholarship-finder-app
npm run build
```
