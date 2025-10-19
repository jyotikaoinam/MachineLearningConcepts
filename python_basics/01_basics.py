# Python Basics Tutorial

# 1. Variables and Data Types
name = "John"  # string
age = 25       # integer
height = 5.9   # float
is_student = True  # boolean

print("Basic Variables:")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Height: {height}")
print(f"Is Student?: {is_student}")

# 2. Lists and Operations
numbers = [1, 2, 3, 4, 5]
fruits = ["apple", "banana", "orange"]

print("\nLists:")
print("Numbers:", numbers)
print("First number:", numbers[0])
print("Last fruit:", fruits[-1])

# 3. Basic Operations
x = 10
y = 5

print("\nBasic Math Operations:")
print(f"Addition: {x + y}")
print(f"Subtraction: {x - y}")
print(f"Multiplication: {x * y}")
print(f"Division: {x / y}")

# 4. Conditional Statements
print("\nConditional Statement Example:")
if age >= 18:
    print("You are an adult")
else:
    print("You are a minor")

# 5. Loops
print("\nLoop Example:")
for fruit in fruits:
    print(f"I like {fruit}")

# 6. Functions
def greet(name):
    return f"Hello, {name}!"

print("\nFunction Example:")
print(greet("Python Learner"))