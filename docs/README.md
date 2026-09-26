# 🎓 Scholarship Finder - AI-Powered Recommendation System

A modern, full-stack scholarship recommendation system built with React (Vite), Flask, and Machine Learning. Find the perfect scholarships tailored to your profile!

## ✨ Features

- **🎯 AI-Powered Recommendations**: ML model trained on 791+ scholarships
- **🔍 Advanced Search & Filters**: Find scholarships by category, state, qualification
- **🌓 Dark/Light Theme**: Seamless theme switching with user preference persistence
- **📊 Interactive Statistics**: Visualize scholarship distribution and trends
- **💫 Modern UI/UX**: Clean, responsive design with smooth animations
- **🎨 Flexbox Layout**: Perfectly responsive across all devices
- **⚡ Fast & Efficient**: Vite-powered React frontend with optimized backend

## 📁 Project Structure

```
Final Year Project/
├── backend/
│   ├── app.py                     # Flask API server
│   └── requirements.txt           # Python dependencies
├── scholarship-finder-app/        # Vite React frontend
│   ├── src/
│   │   ├── components/            # React components
│   │   │   ├── Header.tsx
│   │   │   ├── SearchForm.tsx
│   │   │   ├── ScholarshipList.tsx
│   │   │   ├── ScholarshipCard.tsx
│   │   │   └── Statistics.tsx
│   │   ├── context/
│   │   │   └── ThemeContext.tsx   # Theme management
│   │   ├── styles/                # Component styles
│   │   │   ├── Header.css
│   │   │   ├── SearchForm.css
│   │   │   ├── ScholarshipList.css
│   │   │   ├── ScholarshipCard.css
│   │   │   └── Statistics.css
│   │   ├── App.tsx                # Main app component
│   │   ├── App.css                # Global styles & theme variables
│   │   └── main.tsx               # Entry point
│   └── package.json
├── DATA/                          # Dataset folder
│   ├── separated_datasets/        # Category-wise datasets
│   └── combined_scholarships.csv
├── build_master_dataset.py        # Dataset merger script
├── train_scholarship_model.py     # ML model trainer
├── master_scholarships_dataset.csv # Master dataset (791 scholarships)
├── scholarship_model.pkl          # Trained ML model
├── Maharashtra_Scholarships_Dataset.csv
├── Scholors.csv
└── README.md                      # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Node.js 18+
- npm or yarn

### 1. Clone and Setup

```bash
cd "c:\Users\Shrijay\Desktop\Final Year Project"
```

### 2. Install Backend Dependencies

```bash
# Install Python packages
pip install -r backend/requirements.txt
```

### 3. Install Frontend Dependencies

```bash
cd scholarship-finder-app
npm install
```

### 4. Start the Backend Server

```bash
# From project root
cd backend
python app.py
```

Backend will run on: `http://localhost:5000`

### 5. Start the Frontend Development Server

```bash
# From scholarship-finder-app directory
npm run dev
```

Frontend will run on: `http://localhost:5173`

## 🎨 Theme System

The application features a sophisticated dark/light theme system:

- **Automatic Persistence**: User preference saved to localStorage
- **CSS Variables**: Dynamic theme switching without page reload
- **Smooth Transitions**: All theme changes animated seamlessly
- **Modern Colors**: Carefully chosen color palettes for both themes

Toggle theme using the sun/moon button in the header!

## 🤖 Machine Learning Model

### Training the Model

The ML model uses TF-IDF (Term Frequency-Inverse Document Frequency) for content-based filtering:

```bash
python train_scholarship_model.py
```

### Model Features

- **Algorithm**: TF-IDF Vectorization + Cosine Similarity
- **Training Data**: 791 unique scholarships
- **Features**: Category, qualification, state, income, description, eligibility
- **Accuracy**: Personalized recommendations based on user profile matching

## 🎯 API Endpoints

### GET `/`
Health check endpoint

### GET `/api/scholarships`
Get all scholarships with optional filters
- Query params: `category`, `state`, `search`, `limit`

### POST `/api/recommend`
Get personalized recommendations
```json
{
  "category": "SC",
  "income": 250000,
  "qualification": "Graduation",
  "state": "Maharashtra",
  "limit": 20
}
```

### GET `/api/scholarship/<id>`
Get detailed information about a specific scholarship

### GET `/api/stats`
Get database statistics

## 📊 Dataset Information

- **Total Scholarships**: 791 unique scholarships
- **Sources**: 
  - education_learning.csv (557)
  - education_social_welfare.csv (75)
  - Maharashtra_Scholarships (31)
  - Scholors.csv (128)
- **Categories**: SC, ST, OBC, EBC, VJNT, SBC, Minority, Open
- **States**: All India + Maharashtra-specific
- **Types**: Government, Private, State, Central

## 🎓 Scholarship Categories

- Scheduled Caste (SC)
- Scheduled Tribe (ST)
- Other Backward Class (OBC)
- Economically Backward Class (EBC)
- Vimukta Jati & Nomadic Tribes (VJNT)
- Special Backward Class (SBC)
- Minority Communities
- Open/General Category

## 🛠️ Technology Stack

### Frontend
- **React 18** with TypeScript
- **Vite** for blazing-fast builds
- **CSS3** with Flexbox
- **Context API** for state management

### Backend
- **Flask** - Python web framework
- **Flask-CORS** - Cross-origin resource sharing
- **Pandas** - Data manipulation
- **Scikit-learn** - Machine learning
- **NumPy** - Numerical computing

### ML/AI
- **TF-IDF Vectorization**
- **Cosine Similarity**
- **Content-Based Filtering**

## 📱 Responsive Design

The application is fully responsive and works seamlessly on:
- 📱 Mobile devices (320px+)
- 💻 Tablets (768px+)
- 🖥️ Desktops (1024px+)
- 🖥️ Large screens (1400px+)

## 🎨 UI Features

- **Smooth Animations**: Page transitions, hover effects, loading states
- **Modern Gradients**: Beautiful color combinations
- **Card-Based Design**: Clean, scannable scholarship cards
- **Modal Popups**: Detailed scholarship information
- **Interactive Charts**: Visual statistics and data representation
- **Accessibility**: ARIA labels, keyboard navigation support

## 🔧 Build for Production

### Frontend Build
```bash
cd scholarship-finder-app
npm run build
```

### Backend Deployment
Use WSGI server like Gunicorn:
```bash
pip install gunicorn
gunicorn -w 4 backend.app:app
```

## 📝 Environment Variables

Create a `.env` file in the backend directory:
```
FLASK_APP=app.py
FLASK_ENV=production
PORT=5000
```

## 🤝 Contributing

Contributions are welcome! Please follow these steps:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## 📄 License

This project is part of a Final Year Project and is available for educational purposes.

## 👨‍💻 Author

**Shrijay**
- Location: Maharashtra, India
- Year: 2026

## 🙏 Acknowledgments

- Data sourced from government scholarship portals
- UI inspiration from modern web applications
- ML techniques from scikit-learn documentation

## 📞 Support

For issues or questions, please create an issue in the repository or contact the development team.

---

**Made with ❤️ for students seeking educational opportunities**

🎓 Empowering education through technology!
