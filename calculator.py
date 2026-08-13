def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Nie można dzielić przez zero!")
    return a / b

def exponentiation(a, b):
    return a ** b

def square_root(a):
    if a < 0:
        raise ValueError("Nie można obliczyć pierwiastka kwadratowego z liczby ujemnej!")
    return a ** 0.5

def logarithm(a, base):
    import math
    if a <= 0 or base <= 0 or base == 1:
        raise ValueError("Nieprawidłowe wartości dla logarytmu!")
    return math.log(a, base)

def sine(angle):
    import math
    return math.sin(math.radians(angle))

def cosine(angle):
    import math
    return math.cos(math.radians(angle))

def tangent(angle):
    import math
    return math.tan(math.radians(angle))

def cotangent(angle):
    import math
    if angle % 180 == 0:
        raise ValueError("Nie można obliczyć cotangensa dla kąta będącego wielokrotnością 180 stopni!")
    return 1 / math.tan(math.radians(angle))

def secant(angle):
    import math
    if angle % 90 == 0 and angle % 180 != 0:
        raise ValueError("Nie można obliczyć secansa dla kąta będącego wielokrotnością 90 stopni!")
    return 1 / math.cos(math.radians(angle))

def cosecant(angle):
    import math
    if angle % 180 == 0:
        raise ValueError("Nie można obliczyć cosecansa dla kąta będącego wielokrotnością 180 stopni!")
    return 1 / math.sin(math.radians(angle))

def factorial(n):
    if n < 0:
        raise ValueError("Nie można obliczyć silni dla liczby ujemnej!")
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

def fibonacci(n):
    if n < 0:
        raise ValueError("Nie można obliczyć liczby Fibonacciego dla liczby ujemnej!")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

print("Wynik dodawania:", add(5, 3))
print("Wynik odejmowania:", subtract(10, 4))
print("Wynik mnożenia:", multiply(6, 7))
print("Wynik dzielenia:", divide(8, 2))
print("Wynik potęgowania:", exponentiation(2, 3))
print("Wynik pierwiastka kwadratowego:", square_root(9))
print("Wynik logarytmu:", logarithm(10, 2))
print("Wynik sinus:", sine(30))
print("Wynik cosinus:", cosine(60))
print("Wynik tangens:", tangent(45))
print("Wynik cotangens:", cotangent(30))
print("Wynik secans:", secant(60))
print("Wynik cosecans:", cosecant(30))
print("Wynik silni:", factorial(5))
print("Wynik liczby Fibonacciego:", fibonacci(10))