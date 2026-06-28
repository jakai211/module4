from app.operation.operations import add, subtract, multiply, divide


class Calculator:

    def calculate(self, operation, a, b):

        if operation == "+":
            return add(a, b)

        if operation == "-":
            return subtract(a, b)

        if operation == "*":
            return multiply(a, b)

        if operation == "/":
            return divide(a, b)

        raise ValueError("Invalid operation")
