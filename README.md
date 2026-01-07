# Python Visualizer

An interactive Python code execution visualizer designed for educational purposes. Step through Python code line-by-line and visualize variable states, call stacks, and execution flow.

## Features

- **Step-by-Step Execution**: Execute Python code one line at a time
- **Variable Tracking**: View local and global variables at each step
- **Call Stack Visualization**: See the function call stack in real-time
- **Console Output**: Capture and display print statements
- **Code Examples**: Pre-built examples for common Python patterns
- **LEGB Scope Visualization**: Understand Python's scope resolution
- **Bytecode & AST**: Advanced features for understanding Python internals

## Architecture

### Backend (Flask + sys.settrace)
- **Framework**: Flask REST API (Port 53576)
- **Execution Engine**: `sys.settrace()` for line-by-line tracking
- **Features**: Real Python execution with frame inspection
- **Location**: `backend/`

### Frontend (React + Vite)
- **Framework**: React 19 with Vite
- **Dev Server**: Port 5176
- **API Communication**: Fetch API with proxy
- **Location**: `frontend/`

## Getting Started

### Option 1: Docker (Recommended)

**Fastest way to run the application:**

```bash
# Start both backend and frontend
docker-compose up --build

# Access the application
# Open browser to http://localhost:5176
```

See [DOCKER.md](DOCKER.md) for detailed Docker instructions.

---

### Option 2: Manual Setup

#### Prerequisites
- Python 3.8+
- Node.js 18+
- npm or yarn

#### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run Flask server
python -m app.main
```

Backend will run on `http://localhost:53576`

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

Frontend will run on `http://localhost:5176`

## Usage

1. **Start Backend**: Ensure Flask server is running on port 53576
2. **Start Frontend**: Open browser to `http://localhost:5176`
3. **Select Example**: Choose from dropdown or write custom Python code
4. **Execute**: Click "▶️ Execute" to run the code
5. **Step Through**: Use "⏭️ Next" and "⏮️ Previous" to step through execution
6. **Observe**: Watch variables, call stack, and console output update in real-time

## API Endpoints

### `GET /api/health`
Health check endpoint
```json
{
  "status": "healthy",
  "message": "Python Visualizer Backend"
}
```

### `POST /api/execute`
Execute Python code and get all execution steps
```json
{
  "code": "x = 10\ny = 20\nprint(x + y)"
}
```

**Response:**
```json
{
  "success": true,
  "total_steps": 3,
  "steps": [...],
  "console_output": ["30"],
  "is_complete": true
}
```

### `POST /api/bytecode`
Get Python bytecode disassembly
```json
{
  "code": "x = 10"
}
```

### `POST /api/ast`
Get Abstract Syntax Tree
```json
{
  "code": "x = 10"
}
```

## How It Works

### sys.settrace() Execution Tracking

The backend uses Python's built-in `sys.settrace()` to track execution:

```python
def trace_function(self, frame, event, arg):
    """Called at each line execution"""
    if event != 'line':
        return self.trace_function

    step = {
        'line_number': frame.f_lineno,
        'locals': frame.f_locals,
        'globals': frame.f_globals,
        'call_stack': self._get_call_stack(frame),
        'code_line': self._get_line_code(frame.f_lineno),
    }
    self.execution_steps.append(step)
    return self.trace_function
```

### Frontend State Management

React manages execution state and allows stepping through:

```javascript
const handleNext = () => {
  const newIndex = currentStepIndex + 1;
  executor.currentStep = newIndex;
  setCurrentStepIndex(newIndex);
  setExecutionState(executor.getState());
};
```

## Code Examples

The visualizer includes examples for:
- Hello World
- Variables & Types
- For Loops
- Function Calls
- LEGB Scope
- List Comprehensions
- Dictionary Operations
- Closures

## Educational Benefits

1. **Visual Learning**: See how Python executes code step-by-step
2. **Scope Understanding**: Visualize local vs global variable resolution
3. **Call Stack**: Understand function calls and returns
4. **Debugging Skills**: Learn to trace execution like a debugger
5. **Python Internals**: Explore bytecode and AST for advanced learners

## Development

### Project Structure

```
Python_Visualizer/
├── backend/
│   ├── app/
│   │   ├── main.py          # Flask API
│   │   ├── executor.py      # PythonExecutor class
│   │   └── examples.py      # Code examples
│   ├── requirements.txt
│   └── README.md
├── frontend/
│   ├── src/
│   │   ├── components/      # React components
│   │   ├── utils/           # API client
│   │   ├── examples/        # Code snippets
│   │   ├── App.jsx          # Main app
│   │   └── main.jsx         # Entry point
│   ├── package.json
│   └── vite.config.js
└── README.md
```

### Building for Production

```bash
# Backend
cd backend
pip install -r requirements.txt

# Frontend
cd frontend
npm run build
```

## Future Enhancements

- [ ] Bytecode visualization UI
- [ ] AST tree viewer
- [ ] LEGB scope chain diagram
- [ ] More code examples
- [ ] Execution timeout/limits
- [ ] Code sharing via URL
- [ ] Syntax highlighting improvements
- [ ] Performance profiling

## Contributing

This is an educational project. Contributions are welcome!

## License

MIT License - See LICENSE file for details

## Author

Patrick Tang

## Acknowledgments

- Inspired by [Python Tutor](http://pythontutor.com/)
- Uses Python's `sys.settrace()` for execution tracking
- Built with React and Flask
