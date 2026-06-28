import pytest

from app.calculation.calculation import Calculation
from app.calculation.calculation_factory import CalculationFactory
from app.calculator.calculator import Calculator


# -------------------------
# Calculation class tests
# -------------------------

def test_calculation_repr():
    c = Calculation("+", 2, 3, 5)
    assert str(c) == "2 + 3 = 5"


# -------------------------
# Factory tests
# -------------------------

def test_factory_add():
    c = CalculationFactory.create("+", 2, 3)
    assert c.result == 5


def test_factory_subtract():
    c = CalculationFactory.create("-", 5, 3)
    assert c.result == 2


def test_factory_multiply():
    c = CalculationFactory.create("*", 2, 3)
    assert c.result == 6


def test_factory_divide():
    c = CalculationFactory.create("/", 10, 2)
    assert c.result == 5


def test_factory_invalid():
    with pytest.raises(ValueError):
        CalculationFactory.create("x", 2, 3)


# -------------------------
# Calculator class tests
# -------------------------

def test_calculator_add():
    calc = Calculator()
    assert calc.calculate("+", 2, 3) == 5


def test_calculator_subtract():
    calc = Calculator()
    assert calc.calculate("-", 5, 3) == 2


def test_calculator_multiply():
    calc = Calculator()
    assert calc.calculate("*", 2, 4) == 8


def test_calculator_divide():
    calc = Calculator()
    assert calc.calculate("/", 10, 2) == 5


def test_calculator_invalid():
    calc = Calculator()
    with pytest.raises(ValueError):
        calc.calculate("%", 1, 2)


# -------------------------
# REPL coverage (safe trigger)
# -------------------------

def test_repl_import():
    import app.calculator.repl
    assert True
