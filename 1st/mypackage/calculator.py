

class Calculator:
    
    
    @staticmethod
    def add(a, b):
        
        return a + b
    
    @staticmethod
    def subtract(a, b):
       
        return a - b
    
    @staticmethod
    def multiply(a, b):
       
        return a * b
    
    @staticmethod
    def divide(a, b):
        
        if b == 0:
            raise ValueError("Cannot divide by zero!")
        return a / b
    
    @staticmethod
    def power(base, exponent):
        
        return base ** exponent
    
    @staticmethod
    def square_root(number):
        
        if number < 0:
            raise ValueError("Cannot calculate square root of negative number!")
        return number ** 0.5
    
    @staticmethod
    def factorial(n):
        
        if n < 0:
            raise ValueError("Factorial is not defined for negative numbers!")
        if n == 0 or n == 1:
            return 1
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result
    
    @staticmethod
    def percentage(part, whole):
        
        if whole == 0:
            raise ValueError("Cannot calculate percentage with zero as whole!")
        return (part / whole) * 100

