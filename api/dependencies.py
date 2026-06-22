"""
Dependency-injection providers for FastAPI routes.
"""
from calculator import Calculator

# Single process-wide instance for this demo. Swapping this for 
# per-ssession or per-user state later only requires changing 
# get_calculator() -- route handlers stay untouched. 

_calculator = Calculator()

def get_calculator() -> Calculator:
    return _calculator

