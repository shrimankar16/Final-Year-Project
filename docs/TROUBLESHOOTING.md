# 🔧 Troubleshooting Guide - No Scholarships Found

## ✅ PROBLEM SOLVED!

The ML model **IS connected and working correctly**. The issue was that the **backend server wasn't running**.

### Test Results ✓
- ✅ Model loads successfully
- ✅ Dataset has 791 scholarships
- ✅ Recommendations work perfectly
- ✅ Got 5 results for test query (SC, Maharashtra, Graduation)

---

## 🚀 HOW TO FIX

### Option 1: Use START_BACKEND_ONLY.bat (Quickest)
```
1. Double-click: START_BACKEND_ONLY.bat
2. Wait for "Running on http://127.0.0.1:5000"
3. Keep this terminal window open
4. Refresh your browser
```

### Option 2: Use START_APPLICATION.bat (Full Restart)
```
1. Close any open terminals
2. Double-click: START_APPLICATION.bat
3. Wait for both servers to start
4. Browser opens automatically
```

### Option 3: Manual Start (If above fails)
```
# Terminal 1 - Backend
cd backend
python app.py

# Terminal 2 - Frontend (if needed)
cd scholarship-finder-app
npm run dev
```

---

## 🔍 How to Verify Backend is Running

### Method 1: Check Terminal Output
Look for this message:
```
✓ Model and dataset loaded successfully!
✓ Total scholarships: 791
🌐 Starting server on http://localhost:5000
```

### Method 2: Open in Browser
Visit: http://localhost:5000

You should see:
```json
{
  "status": "online",
  "message": "Scholarship Recommendation API",
  "total_scholarships": 791
}
```

### Method 3: PowerShell Test
```powershell
Invoke-WebRequest -Uri "http://localhost:5000/" | ConvertFrom-Json
```

---

## 🎯 Common Issues & Solutions

### Issue 1: "No scholarships found" in UI
**Cause**: Backend server not running  
**Solution**: Start backend using one of the options above

### Issue 2: "Connection refused" or "Failed to fetch"
**Cause**: Backend server not started or crashed  
**Solution**: 
1. Check if backend terminal is open
2. Look for error messages in terminal
3. Restart backend server

### Issue 3: Backend starts but immediately closes
**Cause**: Missing dependencies or file not found  
**Solution**:
```bash
cd backend
pip install flask flask-cors pandas scikit-learn numpy
python app.py
```

### Issue 4: "Module not found" error
**Cause**: Missing Python packages  
**Solution**:
```bash
pip install flask flask-cors pandas scikit-learn numpy
```

### Issue 5: Port 5000 already in use
**Cause**: Another application using port 5000  
**Solution**:
```bash
# Windows: Find and kill process
netstat -ano | findstr :5000
taskkill /PID <process_id> /F

# Then restart backend
```

---

## 📊 Expected Behavior

### When Working Correctly:

1. **Start Backend**
   ```
   🚀 SCHOLARSHIP RECOMMENDATION API SERVER
   Loading model from: ...\scholarship_model.pkl
   Loading data from: ...\master_scholarships_dataset.csv
   ✓ Model and dataset loaded successfully!
   ✓ Total scholarships: 791
   🌐 Starting server on http://localhost:5000
   ```

2. **Make Request from UI**
   - Select: SC, Maharashtra, Graduation, Income 15000
   - Click "Find My Scholarships"
   - See: Multiple scholarship cards appear
   - Each card shows: Name, category, state, match score

3. **Backend Terminal Shows**
   ```
   127.0.0.1 - - [Date] "POST /api/recommend HTTP/1.1" 200 -
   ```

---

## 🧪 Test the Backend Directly

### Test 1: Health Check
```bash
curl http://localhost:5000/
```

Expected:
```json
{
  "status": "online",
  "total_scholarships": 791
}
```

### Test 2: Get Recommendations (PowerShell)
```powershell
$body = @{
    category = "SC"
    income = 250000
    qualification = "Graduation"
    state = "Maharashtra"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:5000/api/recommend" `
    -Method POST `
    -Body $body `
    -ContentType "application/json"
```

Expected: JSON with recommendations array

### Test 3: Search Scholarships
```bash
curl "http://localhost:5000/api/scholarships?limit=5"
```

Expected: JSON with 5 scholarships

---

## 🔧 Files Verification

Check that these files exist:

```
✓ scholarship_model.pkl (5.1 MB) - Trained model
✓ master_scholarships_dataset.csv (2.6 MB) - Dataset
✓ scripts/train_scholarship_model.py - Model definition
✓ backend/app.py - API server
```

Run this check:
```powershell
cd "C:\Users\Shrijay\Desktop\Final Year Project"

if (Test-Path "scholarship_model.pkl") { 
    Write-Host "✓ Model found" 
} else { 
    Write-Host "✗ Model MISSING" 
}

if (Test-Path "master_scholarships_dataset.csv") { 
    Write-Host "✓ Dataset found" 
} else { 
    Write-Host "✗ Dataset MISSING" 
}

if (Test-Path "backend/app.py") { 
    Write-Host "✓ Backend found" 
} else { 
    Write-Host "✗ Backend MISSING" 
}
```

---

## 📝 Step-by-Step Recovery

If nothing works, follow these steps:

### Step 1: Stop Everything
```
1. Close all terminal windows
2. Close browser tabs
3. Wait 5 seconds
```

### Step 2: Verify Files
```
1. Check scholarship_model.pkl exists (5.1 MB)
2. Check master_scholarships_dataset.csv exists (2.6 MB)
3. Check backend/app.py exists
```

### Step 3: Test Backend Manually
```
1. Open PowerShell in project folder
2. Run: cd backend
3. Run: python app.py
4. Look for "✓ Model and dataset loaded successfully!"
5. Look for "Total scholarships: 791"
6. Keep this window open!
```

### Step 4: Test API
```
1. Open browser
2. Visit: http://localhost:5000
3. Should see: {"status":"online","total_scholarships":791}
```

### Step 5: Start Frontend
```
1. Open NEW PowerShell window
2. cd scholarship-finder-app
3. npm run dev
4. Visit: http://localhost:5173
```

### Step 6: Try Again
```
1. Select category, state, qualification, income
2. Click "Find My Scholarships"
3. Should see results!
```

---

## 🎯 Quick Checklist

Before asking for help, verify:

- [ ] Backend terminal is open and shows "Running on http://127.0.0.1:5000"
- [ ] Backend loaded 791 scholarships (check terminal output)
- [ ] http://localhost:5000 responds in browser
- [ ] Frontend is running on http://localhost:5173
- [ ] Browser console (F12) shows no CORS errors
- [ ] scholarship_model.pkl file exists (5.1 MB)
- [ ] master_scholarships_dataset.csv exists (2.6 MB)

---

## 💡 Pro Tips

1. **Keep Backend Terminal Visible**
   - Don't minimize it
   - Watch for error messages
   - See API requests in real-time

2. **Check Browser Console**
   - Press F12
   - Look at Console tab
   - Look for red errors

3. **One Thing at a Time**
   - Start backend first
   - Verify it works (visit localhost:5000)
   - Then start frontend

4. **Use START_BACKEND_ONLY.bat**
   - Simplest way to start
   - Just keeps backend running
   - Frontend may already be running

---

## 🆘 Still Not Working?

1. **Run the test script:**
   ```bash
   python test_backend.py
   ```
   This will show exactly what's wrong.

2. **Check Python version:**
   ```bash
   python --version
   ```
   Should be 3.8 or higher

3. **Reinstall dependencies:**
   ```bash
   pip install --upgrade flask flask-cors pandas scikit-learn numpy
   ```

4. **Check file paths in backend/app.py:**
   - Line ~20: model_path should point to scholarship_model.pkl
   - Line ~21: data_path should point to master_scholarships_dataset.csv

---

## ✅ SUCCESS INDICATORS

You'll know it's working when:

1. ✅ Backend terminal shows "✓ Model and dataset loaded successfully!"
2. ✅ Backend shows "✓ Total scholarships: 791"
3. ✅ http://localhost:5000 shows JSON response
4. ✅ UI shows scholarship cards after search
5. ✅ Cards have names, categories, and match scores

---

**Last Updated**: After fixing model connection issue  
**Status**: ✅ Model verified working - just need to start server!
