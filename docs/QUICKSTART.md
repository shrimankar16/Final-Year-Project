# 🚀 Quick Start Guide - Scholarship Finder

## ⚡ Fastest Way to Start (30 seconds)

### 1. Double-Click to Launch
```
📁 Final Year Project/
   └── 📄 START_APPLICATION.bat  ← DOUBLE-CLICK THIS
```

### 2. Wait for Servers
You'll see two terminal windows open:
- **Terminal 1**: Flask Backend (Port 5000)
- **Terminal 2**: Vite Frontend (Port 5173)

### 3. Browser Opens Automatically
Your default browser will open to: `http://localhost:5173`

### 4. Start Using! 🎉
- Click **🎯 Recommend** to get personalized scholarships
- Fill in your details and click "Find My Scholarships"
- Browse results and click cards for details

---

## 📋 Prerequisites Check

Before starting, ensure you have:

### ✅ Python 3.8+
```bash
python --version
# Should show: Python 3.x.x
```

### ✅ Node.js 18+
```bash
node --version
# Should show: v18.x.x or higher
```

### ✅ npm 9+
```bash
npm --version
# Should show: 9.x.x or higher
```

**Don't have these?**
- Install Python: https://www.python.org/downloads/
- Install Node.js: https://nodejs.org/ (includes npm)

---

## 🛠️ Manual Setup (if needed)

### Step 1: Install Backend Dependencies
```bash
cd "c:\Users\Shrijay\Desktop\Final Year Project"
pip install flask flask-cors pandas scikit-learn numpy
```

### Step 2: Install Frontend Dependencies
```bash
cd scholarship-finder-app
npm install
```

### Step 3: Start Backend
```bash
cd backend
python app.py
```
✅ Backend running on: http://localhost:5000

### Step 4: Start Frontend (New Terminal)
```bash
cd scholarship-finder-app
npm run dev
```
✅ Frontend running on: http://localhost:5173

---

## 🎯 First Time Using?

### Test with Sample Profile

1. **Click "🎯 Recommend"** in the header

2. **Fill the form:**
   - Category: `SC`
   - State: `Maharashtra`
   - Qualification: `Graduation`
   - Income: `250000`

3. **Click "✨ Find My Scholarships"**

4. **You should see ~20 scholarships** with match scores!

5. **Click any card** to view full details

---

## 🌓 Try the Theme Toggle

Click the **☀️/🌙 icon** in the top-right corner to switch between:
- 🌙 **Dark Mode** (default) - Easy on eyes
- ☀️ **Light Mode** - Bright and clear

Your preference is saved automatically!

---

## 📊 Explore Features

### 🎯 Recommend Tab
- Get AI-powered personalized matches
- See compatibility scores
- Filter by your profile

### 🔍 Search Tab
- Browse all scholarships
- Filter by category and state
- Search by keywords

### 📊 Statistics Tab
- View total scholarships
- See distribution charts
- Explore trends

---

## ❓ Common First-Time Issues

### Issue: "Command not found" Error
**Solution**: Install Python or Node.js (see Prerequisites)

### Issue: "Port already in use"
**Solution**: 
```bash
# Kill processes on ports
taskkill /F /IM python.exe
taskkill /F /IM node.exe
```

### Issue: "Module not found"
**Solution**: 
```bash
# Reinstall backend
pip install -r backend/requirements.txt

# Reinstall frontend
cd scholarship-finder-app
npm install
```

### Issue: Browser doesn't open
**Solution**: Manually visit `http://localhost:5173`

### Issue: No scholarships found
**Solution**: Try different filters or "All Categories" + "All India"

---

## 🎓 Usage Tips

### For Students
1. Be honest with your profile details
2. Check multiple categories if applicable
3. Read full eligibility before applying
4. Save important application links
5. Apply early for deadlines

### For Exploring
1. Try Search mode first to browse
2. Use Statistics to understand data
3. Test with different combinations
4. Click cards for more information
5. Toggle theme for comfort

---

## 🔧 Stopping the Application

### Method 1: Close Terminal Windows
Simply close both terminal windows that opened

### Method 2: Use Ctrl+C
In each terminal:
1. Press `Ctrl+C`
2. Confirm if asked
3. Close terminal

---

## 📱 Mobile/Tablet Use

1. **Find your computer's IP address:**
   ```bash
   ipconfig
   # Look for: IPv4 Address
   ```

2. **On your mobile device:**
   - Connect to same WiFi
   - Open browser
   - Visit: `http://YOUR-IP:5173`
   - Example: `http://192.168.1.100:5173`

---

## 🎉 You're Ready!

The application is now running and ready to help you find scholarships!

### Quick Navigation
- **Home**: Main recommendation page
- **Recommend**: AI-powered matching
- **Search**: Manual browsing
- **Statistics**: Data insights

### Need More Help?
- 📖 Full User Guide: `USER_GUIDE.md`
- 🔧 Technical Docs: `TECHNICAL_DOCUMENTATION.md`
- 📊 Project Summary: `PROJECT_SUMMARY.md`

---

## 🌟 Next Steps

1. ✅ Start the application
2. ✅ Get your first recommendations
3. ✅ Explore different features
4. ✅ Find suitable scholarships
5. ✅ Start applying!

---

**Happy Scholarship Hunting! 🎓**

*Made with ❤️ to help students achieve their dreams*
