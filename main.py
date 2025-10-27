class Calculator:
    def __init__(self, result: float=0.0):
        self.result = result
    def __init__(self):
        self.result = 0.0
        print("Calculator initialized.")
    def add(self, a: float, b: float) -> float:
        self.result = a + b
        print(f"Performed addition: {a} + {b} = {self.result}")
        return self.result
    def subtract(self, a: float, b: float) -> float:
        self.result = a - b
        print(f"Performed subtraction: {a} - {b} = {self.result}")
        return self.result
    def multiply(self, a: float, b: float) -> float:
        self.result = a * b
        print(f"Performed multiplication: {a} * {b} = {self.result}")
        return self.result
    def divide(self, a: float, b: float) -> float:
        if b == 0:
            print("Error: Cannot divide by zero.")
            return None # Indicate error
        self.result = a / b
        print(f"Performed division: {a} / {b} = {self.result}")
        return self.result
    def getResult(self) -> float:
        return self.result
    def clear(self) -> None:
        self.result = 0.0
        print("Calculator state cleared. Result reset to 0.0.")

class CalculatorUI:
    def __init__(self, calculator: Calculator=None, 1=None):
        self.calculator = calculator
        self.1 = 1
    def __init__(self):
        self.calculator = Calculator()
        print("CalculatorUI initialized.")
    def start(self) -> None:
        print("Welcome to the Python Calculator!")
        running = True
        while running:
            self.showMenu()
            choice = input("Enter your choice (1-6): ").strip()
            if choice == '6':
                running = False
            elif choice == '5':
                self.calculator.clear()
            elif choice in ['1', '2', '3', '4']:
                self.performCalculation(choice)
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")
            print("-" * 30) # Separator for better readability
        print("Thank you for using the calculator. Goodbye!")
    def showMenu(self) -> None:
        print("\n--- Calculator Menu ---")
        print(f"Current Result: {self.calculator.getResult()}")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Clear Result")
        print("6. Exit")
        print("-----------------------")
    def getNumberInput(self, prompt: str) -> float:
        while True:
            try:
                value = float(input(prompt))
                return value
            except ValueError:
                print("Invalid input. Please enter a floating-point number.")
    def performCalculation(self, choice: str) -> None:
        num1 = self.getNumberInput("Enter first number: ")
        num2 = self.getNumberInput("Enter second number: ")
        operator = ""
        calc_result = None # Use None to indicate potential error/no result yet
        if choice == '1':
            operator = "+"
            calc_result = self.calculator.add(num1, num2)
        elif choice == '2':
            operator = "-"
            calc_result = self.calculator.subtract(num1, num2)
        elif choice == '3':
            operator = "*"
            calc_result = self.calculator.multiply(num1, num2)
        elif choice == '4':
            operator = "/"
            calc_result = self.calculator.divide(num1, num2)
        if calc_result is not None:
            print(f"Result: {num1} {operator} {num2} = {calc_result}")
        else:
            pass

if __name__ == "__main__":
    calculator = Calculator()
    try:
        calculator_ui = CalculatorUI(calculator)
    except TypeError:
        calculator_ui = CalculatorUI()
    if hasattr(calculator_ui, 'calculator') and getattr(calculator_ui, 'calculator', None) is None:
        setattr(calculator_ui, 'calculator', calculator)
    if hasattr(calculator_ui, 'start') and callable(getattr(calculator_ui, 'start')):
        calculator_ui.start()

