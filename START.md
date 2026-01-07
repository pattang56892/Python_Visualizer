# Quick Start Guide - Python Visualizer

## 🚀 Running the Application

### Option 1: Docker (Recommended - Single Command)

```bash
# Navigate to project directory
cd C:\Users\patta\Downloads\Programming\11_Python\Python_Visualizer

# Start everything with Docker
docker-compose up --build
```

**Open browser to:** `http://localhost:5176`

That's it! Both backend and frontend are running.

See [DOCKER.md](DOCKER.md) for more Docker commands.

---

### Option 2: Manual Setup (Two Terminals)

### Terminal 1 - Backend (Flask)

```bash
cd C:\Users\patta\Downloads\Programming\11_Python\Python_Visualizer\backend

# Create virtual environment (first time only)
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Install dependencies (first time only)
pip install -r requirements.txt

# Run Flask server
python -m app.main
```

**Backend will run on:** `http://localhost:53576`

---

### Terminal 2 - Frontend (React)

```bash
cd C:\Users\patta\Downloads\Programming\11_Python\Python_Visualizer\frontend

# Install dependencies (first time only)
npm install

# Start development server
npm run dev
```

**Frontend will run on:** `http://localhost:5176`

---

## ✅ Testing the Application

1. **Open Browser**: Navigate to `http://localhost:5176`
2. **Check Connection**: Green "● Connected" indicator should appear
3. **Select Example**: Choose "Hello World" from dropdown
4. **Execute**: Click "▶️ Execute" button
5. **Step Through**: Click "⏭️ Next" to step through execution
6. **Watch Variables**: Observe variable updates in the right panel

---

## 🔧 Troubleshooting

### Backend not connecting
- Verify Flask server is running on port 53576
- Check terminal for errors
- Ensure Python 3.8+ is installed

### Frontend errors
- Run `npm install` in frontend directory
- Check Node.js version (18+ required)
- Clear browser cache

### CORS errors
- Backend already configured with CORS headers
- Verify proxy in `vite.config.js`

---

## 📝 Quick Test Code

Try this in the code editor:

```python
# Simple test
x = 10
y = 20
total = x + y
print(f"Result: {total}")
```

Execute and step through to see variables update!
