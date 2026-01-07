# Python Visualizer - Backend API

Flask-based REST API for executing Python code step-by-step and capturing execution state.

## Features

- **Step-by-step execution** using `sys.settrace()`
- **Variable tracking** at each execution step
- **Call stack visualization**
- **Console output capture**
- **Bytecode disassembly** (educational)
- **AST parsing** (educational)

## Installation

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Running the Server

```bash
# Navigate to app directory
cd app

# Run Flask server
python main.py
```

Server will start on `http://localhost:53576`

## API Endpoints

### Health Check
```
GET /api/health
```

Response:
```json
{
  "status": "healthy",
  "message": "Python Visualizer API is running"
}
```

### Execute Code
```
POST /api/execute
Content-Type: application/json

{
  "code": "x = 10\ny = 20\nprint(x + y)"
}
```

Response:
```json
{
  "success": true,
  "steps": [
    {
      "step_number": 1,
      "line_number": 1,
      "function_name": "<module>",
      "locals": {"x": {"value": 10, "type": "int"}},
      "globals": {},
      "call_stack": [...],
      "code_line": "x = 10"
    }
  ],
  "console_output": ["30"],
  "is_complete": true,
  "total_steps": 3
}
```

### Get Bytecode
```
POST /api/bytecode
Content-Type: application/json

{
  "code": "x = 10"
}
```

Response:
```json
{
  "success": true,
  "bytecode": "  1           0 LOAD_CONST               0 (10)\n              2 STORE_NAME               0 (x)\n..."
}
```

### Get AST
```
POST /api/ast
Content-Type: application/json

{
  "code": "x = 10"
}
```

Response:
```json
{
  "success": true,
  "ast": "Module(\n  body=[\n    Assign(...)])"
}
```

## Architecture

```
backend/
├── app/
│   ├── main.py          # Flask API endpoints
│   ├── executor.py      # PythonExecutor class (core logic)
│   └── examples.py      # Example code snippets
├── tests/               # Unit tests
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## How It Works

### Execution Tracking with `sys.settrace()`

The `PythonExecutor` class uses Python's built-in `sys.settrace()` function to intercept code execution at each line:

1. **Setup**: Register trace function with `sys.settrace()`
2. **Execution**: Python interpreter calls trace function before each line
3. **Capture**: Extract frame data (variables, line number, call stack)
4. **Serialize**: Convert to JSON-serializable format
5. **Return**: Send all steps to frontend

### Example Flow

```python
code = "x = 10\ny = x + 5"
executor = PythonExecutor(code)
result = executor.execute()

# result['steps'] contains:
# Step 1: x = 10, locals = {x: 10}
# Step 2: y = x + 5, locals = {x: 10, y: 15}
```

## Development

### Running Tests

```bash
python -m pytest tests/
```

### Code Style

```bash
# Format code
black app/

# Lint code
flake8 app/
```

## Security Considerations

**IMPORTANT**: This API executes arbitrary Python code. For production use:

1. Run in isolated container (Docker)
2. Implement execution timeout
3. Restrict resource usage (memory, CPU)
4. Sandbox environment
5. Rate limiting

For educational/local use only in current form.

## License

MIT License
