# A Strategy Registry / Factory 
"""
For larger systems, a registry maps string keys to strategy instances,
enabling dynamic dispatch, useful for command-line calculators, 
REST APIs, or GUI-driven tools.

Registry mapping string keys to OperationStrategy instances.
"""

from .strategy import (OperationStrategy, AddOperation, SubtractOperation,
                       MultiplyOperation, DivisionOperation, PowerOperation,
                       ModuloOperation, SqrtOperation,
                       PercentageOfOperation)

class OperationRegistry:
    _registry: dict[str, OperationStrategy] = {}

    @classmethod
    def register(cls, key: str, strategy: OperationStrategy) -> None:
        cls._registry[key] = strategy

    @classmethod
    def get(cls, key: str) -> OperationStrategy:
        if key not in cls._registry:
            raise KeyError(f'Unknown operation: {key}')
        return cls._registry[key]
    
    @classmethod
    def keys(cls) -> list[str]:
        return list(cls._registry.keys())

# Bootstrap the registry 
OperationRegistry.register('add', AddOperation())
OperationRegistry.register('subtract', SubtractOperation())
OperationRegistry.register('multiply', MultiplyOperation())
OperationRegistry.register('divide', DivisionOperation())
OperationRegistry.register('power', PowerOperation())
OperationRegistry.register('modulo', ModuloOperation())
OperationRegistry.register('sqrt', SqrtOperation())
OperationRegistry.register("percentage_of", PercentageOfOperation())