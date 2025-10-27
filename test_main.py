import unittest
from unittest.mock import patch, call
from io import StringIO
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_numbers(self):
        result = self.calculator.add(5.2, 3.1)
        self.assertEqual(result, 8.3)
        self.assertEqual(self.calculator.getResult(), 8.3)

    def test_add_mixed_sign_and_zero(self):
        result = self.calculator.add(-7.5, 7.5)
        self.assertEqual(result, 0.0)
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_subtract_positive_numbers(self):
        result = self.calculator.subtract(10.5, 3.2)
        self.assertEqual(result, 7.3)
        self.assertEqual(self.calculator.getResult(), 7.3)

    def test_subtract_negative_numbers(self):
        result = self.calculator.subtract(-5.5, -2.0)
        self.assertEqual(result, -3.5)
        self.assertEqual(self.calculator.getResult(), -3.5)

    def test_multiply_positive_numbers(self):
        result = self.calculator.multiply(2.5, 3.0)
        self.assertEqual(result, 7.5)
        self.assertEqual(self.calculator.getResult(), 7.5)

    def test_multiply_with_negative_and_zero(self):
        result = self.calculator.multiply(-5.0, 0.0)
        self.assertEqual(result, 0.0)
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_divide_positive_numbers(self):
        result = self.calculator.divide(10.0, 2.5)
        self.assertEqual(result, 4.0)
        self.assertEqual(self.calculator.getResult(), 4.0)

    def test_divide_resulting_in_zero(self):
        result = self.calculator.divide(0.0, -5.5)
        self.assertEqual(result, 0.0)
        self.assertEqual(self.calculator.getResult(), 0.0)

    @patch('sys.stdout', new_callable=StringIO)
    def test_divide_by_zero(self, stdout_mock):
        result = self.calculator.divide(15.7, 0.0)
        self.assertIsNone(result)
        self.assertEqual(stdout_mock.getvalue().strip(), "Error: Cannot divide by zero.")

    def test_get_result(self):
        self.calculator.add(5, 3)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_clear_result(self):
        self.calculator.add(5, 3)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

class TestCalculatorUI(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)

    @patch('builtins.input', side_effect=['1', '10.0', '5.0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_add_operation(self, stdout_mock, mock_input):
        self.ui.start()
        expected_output = [
            "Welcome to the Python Calculator!",
            "\n--- Calculator Menu ---",
            "Current Result: 0.0",
            "1. Add",
            "2. Subtract",
            "3. Multiply",
            "4. Divide",
            "5. Clear Result",
            "6. Exit",
            "-----------------------",
            "Performed addition: 10.0 + 5.0 = 15.0",
            "Result: 10.0 + 5.0 = 15.0",
            "\n--- Calculator Menu ---",
            "Current Result: 15.0",
            "1. Add",
            "2. Subtract",
            "3. Multiply",
            "4. Divide",
            "5. Clear Result",
            "6. Exit",
            "-----------------------",
            "Thank you for using the calculator. Goodbye!"
        ]
        actual_output = stdout_mock.getvalue().splitlines()
        # Filter out lines that depend on the exact address of the Calculator object
        actual_output = [line for line in actual_output if "Calculator initialized" not in line and "CalculatorUI initialized" not in line and "Calculator state cleared" not in line]
        
        filtered_expected_output = []
        for line in expected_output:
            if "Current Result:" in line:
                filtered_expected_output.append(line)
            elif "Performed addition:" in line:
                filtered_expected_output.append(line)
            elif "Result: 10.0 + 5.0 = 15.0" in line:
                 filtered_expected_output.append(line)
            elif line in ["Welcome to the Python Calculator!", "\n--- Calculator Menu ---", "1. Add", "2. Subtract", "3. Multiply", "4. Divide", "5. Clear Result", "6. Exit", "-----------------------", "Thank you for using the calculator. Goodbye!"]:
                filtered_expected_output.append(line)
        
        filtered_actual_output = []
        for line in actual_output:
            if "Current Result:" in line:
                filtered_actual_output.append(line)
            elif "Performed addition:" in line:
                filtered_actual_output.append(line)
            elif "Result: 10.0 + 5.0 = 15.0" in line:
                 filtered_actual_output.append(line)
            elif line in ["Welcome to the Python Calculator!", "\n--- Calculator Menu ---", "1. Add", "2. Subtract", "3. Multiply", "4. Divide", "5. Clear Result", "6. Exit", "-----------------------", "Thank you for using the calculator. Goodbye!"]:
                filtered_actual_output.append(line)

        self.assertListEqual(filtered_actual_output, filtered_expected_output)
        self.assertEqual(self.calculator.getResult(), 15.0)

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_clear_operation(self, stdout_mock, mock_input):
        self.calculator.add(10, 5)
        self.ui = CalculatorUI(self.calculator) # Re-initialize to reflect calc changes
        self.ui.start()
        expected_output = [
            "\n--- Calculator Menu ---",
            "Current Result: 15.0",
            "1. Add",
            "2. Subtract",
            "3. Multiply",
            "4. Divide",
            "5. Clear Result",
            "6. Exit",
            "-----------------------",
            "Calculator state cleared. Result reset to 0.0.",
            "\n--- Calculator Menu ---",
            "Current Result: 0.0",
             "1. Add",
            "2. Subtract",
            "3. Multiply",
            "4. Divide",
            "5. Clear Result",
            "6. Exit",
            "-----------------------",
           "Thank you for using the calculator. Goodbye!"
        ]

        actual_output = stdout_mock.getvalue().splitlines()
        actual_output = [line for line in actual_output if "Calculator initialized" not in line and "CalculatorUI initialized" not in line]

        filtered_expected_output = []
        for line in expected_output:
            if "Current Result:" in line:
                filtered_expected_output.append(line)
            elif line in ["\n--- Calculator Menu ---", "1. Add", "2. Subtract", "3. Multiply", "4. Divide", "5. Clear Result", "6. Exit", "-----------------------", "Calculator state cleared. Result reset to 0.0.", "Thank you for using the calculator. Goodbye!"]:
                filtered_expected_output.append(line)
                
        filtered_actual_output = []
        for line in actual_output:
            if "Current Result:" in line:
                filtered_actual_output.append(line)
            elif line in ["\n--- Calculator Menu ---", "1. Add", "2. Subtract", "3. Multiply", "4. Divide", "5. Clear Result", "6. Exit", "-----------------------", "Calculator state cleared. Result reset to 0.0.", "Thank you for using the calculator. Goodbye!"]:
                filtered_actual_output.append(line)

        self.assertListEqual(filtered_actual_output, filtered_expected_output)
        self.assertEqual(self.calculator.getResult(), 0.0)

    @patch('builtins.input', side_effect=['4', '10', '0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_divide_by_zero_operation(self, stdout_mock, mock_input):
        self.ui.start()
        expected_output = [
            "\n--- Calculator Menu ---",
            "Current Result: 0.0",
            "1. Add",
            "2. Subtract",
            "3. Multiply",
            "4. Divide",
            "5. Clear Result",
            "6. Exit",
            "-----------------------",
            "Error: Cannot divide by zero.",
            "\n--- Calculator Menu ---",
            "Current Result: 0.0",
            "1. Add",
            "2. Subtract",
            "3. Multiply",
            "4. Divide",
            "5. Clear Result",
            "6. Exit",
            "-----------------------",
            "Thank you for using the calculator. Goodbye!"
        ]
        actual_output = stdout_mock.getvalue().splitlines()
        actual_output = [line for line in actual_output if "Calculator initialized" not in line and "CalculatorUI initialized" not in line]

        filtered_expected_output = []
        for line in expected_output:
            if "Current Result:" in line:
                filtered_expected_output.append(line)
            elif line in ["\n--- Calculator Menu ---", "1. Add", "2. Subtract", "3. Multiply", "4. Divide", "5. Clear Result", "6. Exit", "-----------------------", "Error: Cannot divide by zero.", "Thank you for using the calculator. Goodbye!"]:
                filtered_expected_output.append(line)

        filtered_actual_output = []
        for line in actual_output:
            if "Current Result:" in line:
                filtered_actual_output.append(line)
            elif line in ["\n--- Calculator Menu ---", "1. Add", "2. Subtract", "3. Multiply", "4. Divide", "5. Clear Result", "6. Exit", "-----------------------", "Error: Cannot divide by zero.", "Thank you for using the calculator. Goodbye!"]:
                filtered_actual_output.append(line)

        self.assertListEqual(filtered_actual_output, filtered_expected_output)
        self.assertEqual(self.calculator.getResult(), 0.0)

    @patch('builtins.input', side_effect=['invalid', '10.0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_get_number_input_invalid_then_valid(self, stdout_mock, mock_input):
        result = self.ui.getNumberInput("Enter a number: ")
        self.assertEqual(result, 10.0)
        self.assertIn("Invalid input. Please enter a floating-point number.", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['1', '5', '3', 'invalid', '4', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_invalid_choice(self, stdout_mock, mock_input):
        self.ui.start()
        self.assertIn("Invalid choice. Please enter a number between 1 and 6.", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['2', '10.0', '5.0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_subtract_operation(self, stdout_mock, mock_input):
        self.ui.start()
        self.assertIn("Performed subtraction: 10.0 - 5.0 = 5.0", stdout_mock.getvalue())
        self.assertIn("Result: 10.0 - 5.0 = 5.0", stdout_mock.getvalue())
        self.assertEqual(self.calculator.getResult(), 5.0)

    @patch('builtins.input', side_effect=['3', '10.0', '5.0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_multiply_operation(self, stdout_mock, mock_input):
        self.ui.start()
        self.assertIn("Performed multiplication: 10.0 * 5.0 = 50.0", stdout_mock.getvalue())
        self.assertIn("Result: 10.0 * 5.0 = 50.0", stdout_mock.getvalue())
        self.assertEqual(self.calculator.getResult(), 50.0)

    @patch('builtins.input', side_effect=['4', '10.0', '5.0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_divide_operation(self, stdout_mock, mock_input):
        self.ui.start()
        self.assertIn("Performed division: 10.0 / 5.0 = 2.0", stdout_mock.getvalue())
        self.assertIn("Result: 10.0 / 5.0 = 2.0", stdout_mock.getvalue())
        self.assertEqual(self.calculator.getResult(), 2.0)