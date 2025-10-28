# def calc(x, y):
#     z = x + y
#     return z
# calc(10, 20)

# def calculator(a, b):
#     sum_result = a + b
#     difference = a - b
#     product = a * b
#     quotient = a / b if b != 0 else "Undefined"
    
#     return sum_result, difference, product, quotient

# # Unpacking the returned values
# sum_result, difference, product, quotient = calculator(10, 5)
# print(f"Addition: {sum_result}")        # Output: 15
# print(f"Subtraction: {difference}")     # Output: 5
# print(f"Multiplication: {product}")  # Output: 50
# print(f"Division: {quotient}")        # Output: 2.0

def greet(*names):
    for name in names:
        print(f"Hello, {name}!")

greet("Alice")           # One argument
greet("Bob", "Charlie")  # Two arguments
greet("David", "Eve", "Frank")  # Three arguments