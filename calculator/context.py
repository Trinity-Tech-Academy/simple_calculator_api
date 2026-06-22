"""
   Context class in the Strategy Pattern 
"""
from typing import Optional

from .strategy import OperationStrategy

class Calculator:
    """
    Context class in the strategy pattern.
    Delegates arithmetic computation to an intercahngeable 
    OperationStrategy. 
    """
    def __init__(self, strategy: Optional[OperationStrategy] = None):
        self._strategy: Optional[OperationStrategy] = strategy
        self._history: list[str] = []

    def set_strategy(self, strategy: OperationStrategy) -> None:
        """Swap the active operation strategy at runtime."""
        self._strategy = strategy

    def compute(self, a: float, b: float) -> float:
        """Execute the current strategy and record the operation"""
        if self._strategy is None:
            raise ValueError("No operation strategy has ben set")
        result = self._strategy.execute(a, b)
        record = f'{a} {self._strategy.symbol} {b} = {result}'
        self._history.append(record)
        return result
    
    def get_history(self) -> list[str]:
        """Return a log of all computations performed"""
        return list(self._history)

    def clear_history(self) -> None:
        self._history.clear()
