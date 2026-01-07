"""
Example Python code snippets for visualization
"""

EXAMPLES = {
    'hello_world': {
        'name': 'Hello World',
        'description': 'Basic print statement',
        'code': '''# Simple Hello World
message = "Hello, Python!"
print(message)'''
    },

    'variables': {
        'name': 'Variables & Types',
        'description': 'Variable assignment and types',
        'code': '''# Variable assignments
x = 10
y = 20
name = "Alice"
is_student = True

# Calculations
total = x + y
print(f"{name} has {total} points")'''
    },

    'loop': {
        'name': 'For Loop',
        'description': 'Iterating through a list',
        'code': '''# For loop example
numbers = [1, 2, 3, 4, 5]
total = 0

for num in numbers:
    total = total + num
    print(f"Current total: {total}")

print(f"Final total: {total}")'''
    },

    'function': {
        'name': 'Function Call',
        'description': 'Defining and calling a function',
        'code': '''# Function definition
def greet(name):
    message = f"Hello, {name}!"
    return message

# Function calls
result1 = greet("Alice")
result2 = greet("Bob")

print(result1)
print(result2)'''
    },

    'scope': {
        'name': 'LEGB Scope',
        'description': 'Local, Enclosing, Global, Built-in scope',
        'code': '''# Global variable
x = "global"

def outer():
    # Enclosing variable
    x = "enclosing"

    def inner():
        # Local variable
        x = "local"
        print(f"Inner: {x}")

    inner()
    print(f"Outer: {x}")

outer()
print(f"Global: {x}")'''
    },

    'list_comprehension': {
        'name': 'List Comprehension',
        'description': 'Creating lists with comprehensions',
        'code': '''# List comprehension
numbers = [1, 2, 3, 4, 5]

# Square each number
squares = [n * n for n in numbers]

# Filter even numbers
evens = [n for n in numbers if n % 2 == 0]

print(f"Squares: {squares}")
print(f"Evens: {evens}")'''
    },

    'dictionary': {
        'name': 'Dictionary Operations',
        'description': 'Working with dictionaries',
        'code': '''# Dictionary creation
person = {
    "name": "Alice",
    "age": 25,
    "city": "New York"
}

# Accessing values
name = person["name"]
age = person["age"]

# Adding new key
person["job"] = "Engineer"

print(f"{name} is {age} years old")'''
    },

    'closure': {
        'name': 'Closure Example',
        'description': 'Function returning another function',
        'code': '''# Closure example
def make_counter():
    count = 0

    def increment():
        nonlocal count
        count = count + 1
        return count

    return increment

# Create counter
counter = make_counter()

# Use counter
result1 = counter()
result2 = counter()
result3 = counter()

print(f"Count: {result3}")'''
    },

    'recursion': {
        'name': 'Recursion',
        'description': 'Recursive factorial function',
        'code': '''# Recursive factorial
def factorial(n):
    if n <= 1:
        return 1
    else:
        result = n * factorial(n - 1)
        return result

# Calculate factorial
answer = factorial(5)
print(f"5! = {answer}")'''
    }
}


def get_example(name: str) -> dict:
    """Get example by name"""
    return EXAMPLES.get(name, EXAMPLES['hello_world'])


def list_examples() -> list:
    """List all available examples"""
    return [
        {
            'key': key,
            'name': value['name'],
            'description': value['description']
        }
        for key, value in EXAMPLES.items()
    ]
