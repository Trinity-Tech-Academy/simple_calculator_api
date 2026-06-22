"""
    Strategy interface and concrete arithmetic strategies.
"""

#STEP 1: Define the strategy interface 
from abc import ABC, abstractmethod
import math 

class OperationStrategy(ABC):
    """Doc: Abstract base class for all calculator operation strategies."""

    @abstractmethod
    def execute(self, a: float, b: float) -> float:
        """Execute the arithmetic operation on operands a and b."""
        ...

    @property
    @abstractmethod
    def symbol(self) -> str:
        """Return the operator symbol for display purposes (e.g., '+', '-')"""
        ...


# STEP 2: Implement Concrete Strategies 
"""Each operation is fully encapsulated in its own class."""

class AddOperation(OperationStrategy):
    def execute(self, a: float, b: float) -> float:
        return a + b 
    
    @property
    def symbol(self) -> str:
        return "+"

class SubtractOperation(OperationStrategy):
    def execute(self, a: float, b: float) -> float: 
        return a - b 
    
    @property
    def symbol(self) -> str:
        return "-"

class MultiplyOperation(OperationStrategy): 
    def execute(self, a: float, b: float) -> float: 
        return a * b
    
    @property
    def symbol(self) -> str: 
        return "*"

class DivisionOperation(OperationStrategy):
    def execute(self, a: float, b: float) -> float: 
        if b == 0:
            raise ValueError("Division by zero is undefined.")
        return a / b 
    
    @property
    def symbol(self) -> str: 
        return "/"

class PowerOperation(OperationStrategy):
    def execute(self, a: float, b: float) -> float: 
        return a ** b 
    
    @property
    def symbol(self) -> str:
        return "^"

class ModuloOperation(OperationStrategy):
    def execute(self, a: float, b: float) -> float: 
        if b == 0: 
            raise ValueError("Modulo by zero is undefined")
        return a % b 
    
    @property
    def symbol(self) -> str: 
        return "%"

class SqrtOperation(OperationStrategy):
    """Computes the square root of 'a', ignoring 'b'."""
    def execute(self, a: float, b: float) -> float:
        if a < 0:
            raise ValueError("Cannot take square root of a negative number.")
        return math.sqrt(a)
    
    @property
    def symbol(self) -> str: 
        return "sqrt"
    
class PercentageOfOperation(OperationStrategy):
    """Computes what percentage 'a' is of 'b'. """
    def execute(self, a: float, b:float) -> float: 
        if b == 0: 
            raise ValueError("Cannot compute a percentage of zero.")
        return (a/b) * 100 
    
    @property 
    def symbol(self) -> str: 
        return "% of "