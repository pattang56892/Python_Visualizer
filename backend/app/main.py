"""
Python Visualizer Backend API
Flask server providing code execution and analysis endpoints
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from .executor import PythonExecutor
import traceback

app = Flask(__name__)

# Enable CORS for frontend communication
CORS(app, resources={
    r"/api/*": {
        "origins": ["http://localhost:5176", "http://localhost:3000"],
        "methods": ["GET", "POST", "OPTIONS"],
        "allow_headers": ["Content-Type"]
    }
})


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'message': 'Python Visualizer API is running'
    })


@app.route('/api/execute', methods=['POST'])
def execute_code():
    """
    Execute Python code step-by-step

    Request body:
    {
        "code": "x = 10\ny = 20\nprint(x + y)"
    }

    Response:
    {
        "success": true,
        "steps": [...],
        "console_output": [...],
        "total_steps": 3
    }
    """
    try:
        # Get code from request
        data = request.get_json()
        code = data.get('code', '')

        if not code:
            return jsonify({
                'success': False,
                'error': 'No code provided'
            }), 400

        # Create executor and run code
        executor = PythonExecutor(code)
        result = executor.execute()

        return jsonify({
            'success': True,
            'steps': result['steps'],
            'console_output': result['console_output'],
            'is_complete': result['is_complete'],
            'total_steps': result['total_steps']
        })

    except Exception as e:
        # Return error details
        return jsonify({
            'success': False,
            'error': str(e),
            'error_type': type(e).__name__,
            'traceback': traceback.format_exc()
        }), 500


@app.route('/api/bytecode', methods=['POST'])
def get_bytecode():
    """
    Get Python bytecode disassembly

    Request body:
    {
        "code": "x = 10"
    }

    Response:
    {
        "success": true,
        "bytecode": "..."
    }
    """
    try:
        data = request.get_json()
        code = data.get('code', '')

        if not code:
            return jsonify({
                'success': False,
                'error': 'No code provided'
            }), 400

        executor = PythonExecutor(code)
        bytecode = executor.get_bytecode()

        return jsonify({
            'success': True,
            'bytecode': bytecode
        })

    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/ast', methods=['POST'])
def get_ast():
    """
    Get Abstract Syntax Tree

    Request body:
    {
        "code": "x = 10"
    }

    Response:
    {
        "success": true,
        "ast": "..."
    }
    """
    try:
        data = request.get_json()
        code = data.get('code', '')

        if not code:
            return jsonify({
                'success': False,
                'error': 'No code provided'
            }), 400

        executor = PythonExecutor(code)
        ast_dump = executor.get_ast()

        return jsonify({
            'success': True,
            'ast': ast_dump
        })

    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'success': False,
        'error': 'Endpoint not found'
    }), 404


@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        'success': False,
        'error': 'Internal server error'
    }), 500


if __name__ == '__main__':
    print("=" * 50)
    print("Python Visualizer Backend API")
    print("=" * 50)
    print("Server starting on http://localhost:53576")
    print("Health check: http://localhost:53576/api/health")
    print("=" * 50)

    app.run(
        host='0.0.0.0',
        port=53576,
        debug=True
    )
