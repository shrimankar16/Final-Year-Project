# 🎓 Scholarship Finder - Complete User Guide

## 📖 Table of Contents
1. [Getting Started](#getting-started)
2. [Features Overview](#features-overview)
3. [How to Use](#how-to-use)
4. [Search vs Recommend](#search-vs-recommend)
5. [Theme Customization](#theme-customization)
6. [Tips for Best Results](#tips-for-best-results)
7. [Troubleshooting](#troubleshooting)

---

## 🚀 Getting Started

### Quick Start (Easiest Way)

1. **Double-click** `START_APPLICATION.bat` in the project folder
2. Wait for both servers to start (takes ~30 seconds)
3. Your browser will automatically open to `http://localhost:5173`
4. Start finding scholarships! 🎉

### Manual Start

#### Option 1: Start Backend First
```bash
cd "c:\Users\Shrijay\Desktop\Final Year Project\backend"
python app.py
```

#### Option 2: Start Frontend
```bash
cd "c:\Users\Shrijay\Desktop\Final Year Project\scholarship-finder-app"
npm run dev
```

---

## ✨ Features Overview

### 🎯 AI-Powered Recommendations
- Get personalized scholarship matches based on your profile
- ML algorithm considers category, income, qualification, and location
- See match percentage for each scholarship

### 🔍 Advanced Search
- Filter by category (SC, ST, OBC, EBC, etc.)
- Filter by state (Maharashtra, All India, etc.)
- Search by keywords in scholarship names and descriptions

### 📊 Statistics Dashboard
- View total scholarships available
- See distribution by type, category, and state
- Interactive visualizations with animated bars

### 🌓 Theme Toggle
- Switch between dark and light modes
- Your preference is automatically saved
- Smooth transitions between themes

### 💫 Modern UI/UX
- Responsive design works on all devices
- Smooth animations and transitions
- Card-based layout for easy browsing
- Modal popups for detailed information

---

## 📱 How to Use

### 1. **Get Recommendations** (Recommended for Students)

**Step 1:** Click on the "🎯 Recommend" tab in the header

**Step 2:** Fill in your profile information:
- **Category**: Select your caste/category (SC, ST, OBC, etc.)
- **State**: Choose your state or "All India"
- **Qualification**: Your current education level
- **Annual Family Income**: Enter in rupees (e.g., 250000)

**Step 3:** Click "✨ Find My Scholarships"

**Step 4:** Browse your personalized results with match scores

**Step 5:** Click any card to view full details

**Step 6:** Click "Apply Now" to visit the official application portal

### 2. **Search Scholarships** (For Exploration)

**Step 1:** Click on the "🔍 Search" tab

**Step 2:** Apply filters:
- Select category (optional)
- Select state (optional)
- Enter search keywords (optional)

**Step 3:** Click "🔍 Search Now"

**Step 4:** Browse through results

**Step 5:** Click cards for more information

### 3. **View Statistics**

**Step 1:** Click on "📊 Statistics" tab

**Step 2:** Explore:
- Total scholarships count
- Distribution by type (Government/Private)
- Top categories
- Top states
- Maharashtra-specific vs All India

---

## 🎯 Search vs Recommend

### When to Use **Recommend** (🎯)
- ✅ You're a student looking for suitable scholarships
- ✅ You want personalized matches
- ✅ You want to see compatibility scores
- ✅ You're ready to apply

### When to Use **Search** (🔍)
- ✅ You're exploring options
- ✅ You want to browse by category/state
- ✅ You're researching scholarship types
- ✅ You're looking for specific keywords

---

## 🌓 Theme Customization

### Switch Themes
1. Click the **sun (☀️)** or **moon (🌙)** icon in the top-right
2. Theme changes instantly
3. Your preference is saved automatically

### Theme Features

#### Dark Theme (Default)
- Easy on eyes, especially at night
- Modern, sleek appearance
- Better for low-light environments

#### Light Theme
- Clear, bright interface
- Traditional appearance
- Better for bright environments

---

## 💡 Tips for Best Results

### For Recommendations

1. **Be Accurate**: Enter your correct income and qualification
2. **Select Right Category**: Choose your actual caste/community category
3. **Choose Location Wisely**: 
   - Select your state for state-specific scholarships
   - Select "All India" for broader options
4. **Review All Matches**: Even 50%+ match can be valuable
5. **Read Full Details**: Click cards to see eligibility requirements

### For Search

1. **Use Specific Keywords**: Try "engineering", "merit", "girl", "post-matric"
2. **Combine Filters**: Use category + state for targeted results
3. **Try Variations**: Search multiple times with different keywords
4. **Explore All Results**: Don't just check the first few

### General Tips

1. **Check Eligibility Carefully**: Read all requirements before applying
2. **Note Application Links**: Save important scholarship URLs
3. **Check Income Limits**: Verify your family income qualifies
4. **Look at Documents**: Prepare required documents in advance
5. **Note Deadlines**: Apply as soon as possible

---

## 🛠️ Troubleshooting

### Application Won't Start

**Problem**: START_APPLICATION.bat doesn't work

**Solutions**:
1. Check if Python is installed: `python --version`
2. Check if Node.js is installed: `node --version`
3. Install dependencies manually:
   ```bash
   pip install -r backend/requirements.txt
   cd scholarship-finder-app
   npm install
   ```

### Backend Server Error

**Problem**: Flask server shows errors

**Solutions**:
1. Check if port 5000 is already in use
2. Verify all Python packages are installed
3. Check if `scholarship_model.pkl` exists
4. Check if `master_scholarships_dataset.csv` exists

### Frontend Won't Load

**Problem**: Browser shows error or blank page

**Solutions**:
1. Check if backend is running on port 5000
2. Clear browser cache (Ctrl + Shift + Delete)
3. Try a different browser
4. Check browser console for errors (F12)

### No Scholarships Found

**Problem**: Search/Recommend returns 0 results

**Solutions**:
1. **For Search**: Try removing filters or using broader keywords
2. **For Recommend**: Try selecting "All Categories" and "All India"
3. Check if your income might be too high for available scholarships
4. Verify the backend API is responding: visit `http://localhost:5000`

### Theme Not Switching

**Problem**: Theme toggle doesn't work

**Solutions**:
1. Refresh the page (F5)
2. Clear browser localStorage:
   - Open DevTools (F12)
   - Go to Application > Storage > Local Storage
   - Delete items and refresh
3. Try a different browser

### API Connection Error

**Problem**: "Failed to fetch" or connection errors

**Solutions**:
1. Verify backend is running: Check `http://localhost:5000`
2. Check CORS settings in backend
3. Disable browser extensions (ad blockers)
4. Check firewall settings

---

## 📊 Understanding Match Scores

### Recommendation Scores Explained

- **90-100%**: Excellent match - Highly recommended
- **70-89%**: Very good match - Strongly consider
- **50-69%**: Good match - Worth applying
- **30-49%**: Fair match - Review carefully
- **Below 30%**: Lower match - Check eligibility thoroughly

**Note**: Lower scores don't mean you're ineligible! Always read full details.

---

## 🎓 Scholarship Categories Explained

### SC (Scheduled Caste)
Previously known as "Depressed Classes". Specific castes listed by government.

### ST (Scheduled Tribe)
Indigenous tribal communities recognized by the Constitution.

### OBC (Other Backward Class)
Socially and educationally backward classes.

### EBC (Economically Backward Class)
Economically weaker sections of society.

### VJNT (Vimukta Jati & Nomadic Tribes)
De-notified tribes and nomadic communities (Maharashtra specific).

### SBC (Special Backward Class)
Additional backward class category in some states.

### Minority
Religious minorities (Muslim, Christian, Sikh, Buddhist, Parsi, Jain).

### Open/General
Open to all categories without restrictions.

---

## 📞 Need Help?

### Resources
- **Technical Issues**: Check the troubleshooting section
- **Scholarship Questions**: Visit official portals
- **Application Help**: Contact scholarship providers directly

### Important Links
- **Maharashtra DBT Portal**: https://mahadbt.maharashtra.gov.in
- **National Scholarship Portal**: https://scholarships.gov.in

---

## 🎉 Success Stories Template

After finding scholarships, track your progress:

1. ✅ Found suitable scholarships
2. ✅ Checked eligibility
3. ✅ Prepared documents
4. ✅ Submitted applications
5. ✅ Received confirmation
6. ✅ Got the scholarship! 🎓

---

## 📝 Application Checklist

Before applying, ensure you have:

- [ ] Valid Aadhaar Card
- [ ] Income Certificate (recent)
- [ ] Caste Certificate (if applicable)
- [ ] Educational certificates & marksheets
- [ ] Bank account details
- [ ] Passport size photographs
- [ ] Bonafide certificate from institution
- [ ] Domicile/Residence certificate
- [ ] Fee receipt (if required)

---

**Made with ❤️ to help students achieve their educational dreams!**

🎓 **Remember**: Every scholarship you find is a step closer to your goals!

---

*Last Updated: September 8, 2026*
