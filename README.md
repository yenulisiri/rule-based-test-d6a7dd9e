# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "The system shall perform addition of two floating-point numbers.",
      "The system shall perform subtraction of two floating-point numbers.",
      "The system shall perform multiplication of two floating-point numbers.",
      "The system shall perform division of two floating-point numbers.",
      "The system shall maintain the current calculation result.",
      "The system shall provide functionality to reset the calculator state.",
      "The system shall display a menu with available operations and the current result.",
      "The system shall handle user menu selection and floating-point number input, including validation.",
      "The system shall execute selected operations, get two numbers from user, perform the operation, and display results in \"num1 operator num2 = result\" format.",
      "The system shall manage application startup (display welcome message, enter main loop) and graceful termination (goodbye message)."
    ],
    "non_functional_requirements": [
      "Operations shall complete within 1 second.",
      "Application shall not exceed 50MB of RAM.",
      "Application shall start within 3 seconds.",
      "System shall handle all input errors gracefully without crashing.",
      "Arithmetic operations shall maintain floating-point precision.",
      "System shall continue operation after handling errors.",
      "Menu options shall be clearly labeled and numbered.",
      "System shall provide immediate feedback for all user actions.",
      "Error messages shall be clear and informative.",
      "Users shall be able to return to main menu after each operation.",
      "Application shall follow object-oriented design principles.",
      "Business logic shall be separated from user interface.",
      "Code shall include appropriate comments and documentation."
    ],
    "constraints": [
      "Application limited to basic arithmetic operations.",
      "No support for complex mathematical functions.",
      "Single-user application (no concurrent usage).",
      "No data persistence between application sessions.",
      "Limited to floating-point number precision."
    ],
    "uml_entities": [
      {
        "name": "Calculator",
        "attributes": [
          "result: float"
        ],
        "methods": [
          "__init__()",
          "add(a: float, b: float): float",
          "subtract(a: float, b: float): float",
          "multiply(a: float, b: float): float",
          "divide(a: float, b: float): float",
          "getResult(): float",
          "clear(): void"
        ]
      },
      {
        "name": "CalculatorUI",
        "attributes": [
          "calculator: Calculator"
        ],
        "methods": [
          "__init__()",
          "start(): void",
          "showMenu(): void",
          "getNumberInput(prompt: str): float",
          "performCalculation(choice: str): void"
        ]
      }
    ],
    "relationships": [
      {
        "from": "CalculatorUI",
        "to": "Calculator",
        "type": "aggregation",
        "label": "uses"
      }
    ],
    "sequence_diagram": {
      "participants": [
        {
          "name": "User",
          "type": "actor"
        },
        {
          "name": "CalculatorUI",
          "type": "control"
        },
        {
          "name": "Calculator",
          "type": "entity"
        }
      ],
      "messages": [
        {
          "order": 1,
          "from": "User",
          "to": "CalculatorUI",
          "message": "start()"
        },
        {
          "order": 2,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "showMenu()"
        },
        {
          "order": 3,
          "from": "CalculatorUI",
          "to": "User",
          "message": "display menu & current result"
        },
        {
          "order": 4,
          "from": "User",
          "to": "CalculatorUI",
          "message": "select '1' (Addition)"
        },
        {
          "order": 5,
          "from": "CalculatorUI",
          "to": "User",
          "message": "prompt for first number"
        },
        {
          "order": 6,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enter number1"
        },
        {
          "order": 7,
          "from": "CalculatorUI",
          "to": "User",
          "message": "prompt for second number"
        },
        {
          "order": 8,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enter number2"
        },
        {
          "order": 9,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "add(number1, number2)"
        },
        {
          "order": 10,
          "from": "Calculator",
          "to": "Calculator",
          "message": "calculate and store result"
        },
        {
          "order": 11,
          "from": "Calculator",
          "to": "CalculatorUI",
          "message": "return result"
        },
        {
          "order": 12,
          "from": "CalculatorUI",
          "to": "User",
          "message": "display operation and result"
        },
        {
          "order": 13,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "showMenu()"
        },
        {
          "order": 14,
          "from": "CalculatorUI",
          "to": "User",
          "message": "display menu & updated current result"
        },
        {
          "order": 15,
          "from": "User",
          "to": "CalculatorUI",
          "message": "select '6' (Exit)"
        },
        {
          "order": 16,
          "from": "CalculatorUI",
          "to": "User",
          "message": "display goodbye message"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "End User",
          "alias": "A1"
        }
      ],
      "system_boundary": {
        "name": "Calculator Application",
        "use_cases": [
          {
            "name": "Perform Addition",
            "alias": "UC1"
          },
          {
            "name": "Perform Subtraction",
            "alias": "UC2"
          },
          {
            "name": "Perform Multiplication",
            "alias": "UC3"
          },
          {
            "name": "Perform Division",
            "alias": "UC4"
          },
          {
            "name": "Clear Calculator State",
            "alias": "UC5"
          },
          {
            "name": "Display Menu",
            "alias": "UC6"
          },
          {
            "name": "Handle User Input",
            "alias": "UC7"
          },
          {
            "name": "Execute Calculation",
            "alias": "UC8"
          },
          {
            "name": "Manage Application Lifecycle",
            "alias": "UC9"
          },
          {
            "name": "Exit Application",
            "alias": "UC10"
          }
        ]
      },
      "associations": [
        {
          "from": "A1",
          "to": "UC1"
        },
        {
          "from": "A1",
          "to": "UC2"
        },
        {
          "from": "A1",
          "to": "UC3"
        },
        {
          "from": "A1",
          "to": "UC4"
        },
        {
          "from": "A1",
          "to": "UC5"
        },
        {
          "from": "A1",
          "to": "UC10"
        },
        {
          "from": "A1",
          "to": "UC9"
        }
      ]
    }
  }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-d6a7dd9e/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-d6a7dd9e/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
