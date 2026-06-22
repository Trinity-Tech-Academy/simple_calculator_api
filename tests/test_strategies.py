import pytest 
from calculator.strategy import AddOperation, DivisionOperation, SqrtOperation
from calculator.context import Calculator 
from calculator.registry import OperationRegistry

class TestAddOperation:
    def setup_method(self):
        self.op = AddOperation()

    def test_positive_numbers(self):
        assert self.op.execute(3, 4) == 7 

class TestDivideOperation:
    def setup_method(self):
        self.op = DivisionOperation()

    def test_division_by_zero_raises(self):
        with pytest.raises(ValueError, match="Division by zero"):
            self.op.execute(5, 0)


class TestCalculatorContext:
    def test_strategy_swap(self):
        calc = Calculator(AddOperation())
        assert calc.compute(2, 3) == 5 

class TestOperationRegistry:
    def test_unknown_key_raises(self):
        with pytest.raises(KeyError):
            OperationRegistry.get("not_a_real_operation")
            