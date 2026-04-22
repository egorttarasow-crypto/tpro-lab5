# калькулятор: функции сложения, вычитания, умножения, деления
def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Division by zero is not allowed."
    return x / y 
# пример использования калькулятора
print(add(10, 5))
print(subtract(10, 5))
print(multiply(10, 5))
print(divide(10, 2))
print(divide(10, 0))