import os
from art import logo


# --- Matematické funkce ---
def add(n1, n2):
    return n1 + n2


def subtract(n1, n2):
    return n1 - n2


def multiply(n1, n2):
    return n1 * n2


def divide(n1, n2):
    if n2 == 0:
        print("Chyba: Dělení nulou není možné.")
        return None  # Vracíme None jako signál chyby
    return n1 / n2


operations = {"+": add, "-": subtract, "*": multiply, "/": divide}


# --- Hlavní funkce kalkulačky ---
def calculator():
    # Vypíšeme logo při každém startu
    print(logo)

    num1 = float(input("Enter first number: "))

    # Vypíšeme symboly operací
    for symbol in operations:
        print(symbol)

    should_continue = True

    while should_continue:
        operation_symbol = input("Pick an operation: ")
        num2 = float(input("Enter next number: "))

        # Získáme funkci a spočítáme výsledek
        calculation_function = operations[operation_symbol]
        answer = calculation_function(num1, num2)

        # --- BUGFIX: Kontrola chyby ---
        if answer is None:
            # Pokud nastala chyba (např. dělení nulou), restartujeme aplikaci
            calculator()
            return  # Ukončíme tuto instanci funkce, aby se program nezbláznil

        print(f"{num1} {operation_symbol} {num2} = {answer}")

        # Dotaz na pokračování
        if input(f"Type 'y' to continue with {answer}, or 'n' to start new: ") == "y":
            num1 = answer
        else:
            should_continue = False
            os.system("cls")  # Vyčistíme obrazovku pro novou hru
            calculator()  # Rekurze - voláme sami sebe


# Spuštění
if __name__ == "__main__":
    calculator()
