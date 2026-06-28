from app.operation.operations import add, subtract, multiply, divide
from app.calculation.calculation import Calculation


class CalculationFactory:

    @staticmethod
    def create(operation, a, b):

        if operation == "+":
            result = add(a, b)

        elif operation == "-":
            result = subtract(a, b)

        elif operation == "*":
            result = multiply(a, b)

        elif operation == "/":
            result = divide(a, b)

        else:
            raise ValueError("Invalid operation")

        return Calculation(operation, a, b, result)
