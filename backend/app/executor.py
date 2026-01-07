"""
Python Execution Engine using sys.settrace()
Provides step-by-step execution for visualization
"""

import sys
import inspect
import ast
import dis
import io
from typing import Dict, List, Any, Optional


class PythonExecutor:
    """Execute Python code step-by-step and capture execution state"""

    def __init__(self, code: str):
        self.code = code
        self.execution_steps = []
        self.console_output = []
        self.current_step = 0
        self.globals_dict = {}
        self.is_complete = False

    def trace_function(self, frame, event, arg):
        """Trace function called at each line execution"""

        # Only trace 'line' events (not 'call', 'return', 'exception')
        if event != 'line':
            return self.trace_function

        # Skip tracing internal Python modules
        filename = frame.f_code.co_filename
        if filename != '<string>':
            return self.trace_function

        # Capture execution state
        step = {
            'step_number': len(self.execution_steps) + 1,
            'line_number': frame.f_lineno,
            'function_name': frame.f_code.co_name,
            'locals': self._serialize_variables(frame.f_locals),
            'globals': self._serialize_variables(self._filter_globals(frame.f_globals)),
            'call_stack': self._get_call_stack(frame),
            'code_line': self._get_line_code(frame.f_lineno),
        }

        self.execution_steps.append(step)

        return self.trace_function

    def _serialize_variables(self, variables: Dict) -> Dict[str, Any]:
        """Convert variables to JSON-serializable format"""
        serialized = {}

        for name, value in variables.items():
            # Skip internal variables
            if name.startswith('__') and name.endswith('__'):
                continue

            try:
                # Get type and string representation
                var_type = type(value).__name__

                # Handle different types
                if isinstance(value, (int, float, str, bool, type(None))):
                    serialized[name] = {
                        'value': value,
                        'type': var_type
                    }
                elif isinstance(value, (list, tuple)):
                    serialized[name] = {
                        'value': list(value),
                        'type': var_type,
                        'length': len(value)
                    }
                elif isinstance(value, dict):
                    serialized[name] = {
                        'value': dict(value),
                        'type': var_type,
                        'length': len(value)
                    }
                elif isinstance(value, set):
                    serialized[name] = {
                        'value': list(value),
                        'type': var_type,
                        'length': len(value)
                    }
                else:
                    # For other objects, just show repr
                    serialized[name] = {
                        'value': repr(value)[:100],  # Limit length
                        'type': var_type
                    }
            except Exception:
                # Skip variables that can't be serialized
                pass

        return serialized

    def _filter_globals(self, globals_dict: Dict) -> Dict:
        """Filter out built-in globals and keep only user-defined"""
        filtered = {}

        for name, value in globals_dict.items():
            # Keep only user-defined variables (not builtins, modules, functions)
            if not name.startswith('__'):
                # Only include simple types in globals view
                if isinstance(value, (int, float, str, bool, list, dict, tuple, set, type(None))):
                    filtered[name] = value

        return filtered

    def _get_call_stack(self, frame) -> List[Dict[str, Any]]:
        """Build call stack from frame objects"""
        stack = []
        current_frame = frame

        while current_frame is not None:
            # Skip internal frames
            if current_frame.f_code.co_filename == '<string>':
                stack.append({
                    'function': current_frame.f_code.co_name,
                    'line': current_frame.f_lineno,
                    'file': 'user_code'
                })

            current_frame = current_frame.f_back

        # Reverse to show outermost frame first
        return list(reversed(stack))

    def _get_line_code(self, line_number: int) -> str:
        """Get the source code for a specific line"""
        lines = self.code.split('\n')
        if 1 <= line_number <= len(lines):
            return lines[line_number - 1].rstrip()
        return ""

    def execute(self) -> Dict[str, Any]:
        """Execute the code and return all execution steps"""

        # Redirect stdout to capture print statements
        old_stdout = sys.stdout
        sys.stdout = io.StringIO()

        # Set up tracing
        sys.settrace(self.trace_function)

        try:
            # Execute the code
            exec(self.code, self.globals_dict)
            self.is_complete = True

        except Exception as e:
            # Capture execution error
            self.is_complete = False
            error_info = {
                'error': True,
                'error_type': type(e).__name__,
                'error_message': str(e),
                'line_number': getattr(e, 'lineno', None)
            }

            # Add error to last step if exists
            if self.execution_steps:
                self.execution_steps[-1]['error'] = error_info
            else:
                # Create error step
                self.execution_steps.append(error_info)

        finally:
            # Stop tracing
            sys.settrace(None)

            # Capture console output
            self.console_output = sys.stdout.getvalue().split('\n')
            sys.stdout = old_stdout

        return {
            'steps': self.execution_steps,
            'console_output': self.console_output,
            'is_complete': self.is_complete,
            'total_steps': len(self.execution_steps)
        }

    def get_bytecode(self) -> str:
        """Get bytecode disassembly for educational purposes"""
        try:
            # Compile code to bytecode
            code_obj = compile(self.code, '<string>', 'exec')

            # Capture dis.dis() output
            old_stdout = sys.stdout
            sys.stdout = io.StringIO()

            dis.dis(code_obj)

            bytecode_output = sys.stdout.getvalue()
            sys.stdout = old_stdout

            return bytecode_output

        except Exception as e:
            return f"Error generating bytecode: {str(e)}"

    def get_ast(self) -> str:
        """Get Abstract Syntax Tree for educational purposes"""
        try:
            tree = ast.parse(self.code)
            return ast.dump(tree, indent=2)
        except Exception as e:
            return f"Error parsing AST: {str(e)}"
