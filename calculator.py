#!/usr/bin/env python3
"""
Simple Calculator - Exemple CI/CD
"""

def add(a, b):
    """Addition"""
    return a + b

def subtract(a, b):
    """Soustraction"""
    return a - b

def multiply(a, b):
    """Multiplication"""
    return a * b

def divide(a, b):
    """Division"""
    if b == 0:
        raise ValueError("Division par zéro impossible")
    return a / b

def power(a, b):
    """Puissance"""
    return a ** b

def main():
    """Fonction principale"""
    print("=== Calculatrice Simple ===")
    print("Opérations disponibles:")
    print("1. Addition (+)")
    print("2. Soustraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Puissance (^)")
    print("6. Quitter")
    
    operations = {
        '1': ('+', add),
        '2': ('-', subtract),
        '3': ('*', multiply),
        '4': ('/', divide),
        '5': ('^', power)
    }
    
    while True:
        try:
            choice = input("\nChoisissez une opération (1-6): ")
            
            if choice == '6':
                print("Au revoir!")
                break
            
            if choice not in operations:
                print("Choix invalide")
                continue
            
            symbol, operation = operations[choice]
            
            a = float(input("Premier nombre: "))
            b = float(input("Deuxième nombre: "))
            
            result = operation(a, b)
            print(f"\n{a} {symbol} {b} = {result}")
            
        except ValueError as e:
            print(f"Erreur: {e}")
        except Exception as e:
            print(f"Erreur inattendue: {e}")

if __name__ == "__main__":
    main()