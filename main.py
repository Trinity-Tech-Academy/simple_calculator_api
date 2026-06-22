"""
FastAPI service exposing the STrategy Pattern calculator.
"""
from fastapi import FastAPI, Depends, HTTPException

from calculator import Calculator, OperationRegistry
from api.schemas import (ComputeRequest, ComputeResponse, \
                         HistoryEntry, HistoryResponse, OperationListResponse)
from api.dependencies import get_calculator

app = FastAPI(
    title="Strategy Pattern Calculator API",
    description=(
        "A REST API over a calculator built with the Strategy design "
        "pattern. Each arithmetic operation is an interchangeable "
        "strategy class; this API is one more client of that same "
        "Calculator context."
    ),
    version="1.0.0",
)

@app.get("/operations", response_model=OperationListResponse, \
         tags=["operations"])
def list_operations() -> OperationListResponse:
    """Return every operation key currently registered."""
    return OperationListResponse(operations=OperationRegistry.keys())

@app.post("/compute", 
            response_model=ComputeResponse,
            responses = {
                400: {"description": "Operation is registered but operands are invalid \
                    (e.g. division by zero)."},
                404: {"description": "Unknown operation key."},
            },
            tags=["compute"],
)
def compute(
    payload: ComputeRequest,
    calc: Calculator = Depends(get_calculator),
) -> ComputeResponse:
    """Execute a computation using the requested strategy."""
    try:
        strategy = OperationRegistry.get(payload.operation)
    except KeyError:
        raise HTTPException(
            status_code=404,
            detail=f"Unkonw operation: '{payload.operation}'. "
                    f"See GET /operations for valid keys.",
        )
    calc.set_strategy(strategy)
    try:
        result = calc.compute(payload.a, payload.b)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    
    return ComputeResponse(
        operation=payload.operation,
        symbol=strategy.symbol,
        a=payload.a,
        b=payload.b,
        result=result,
    )

@app.get("/history", response_model=HistoryResponse, tags=["history"])
def get_history(calc: Calculator = Depends(get_calculator)) -> HistoryResponse:
    """Return the full computation history."""
    entries = [HistoryEntry(record=r) for r in calc.get_history()]
    return HistoryResponse(entries=entries)

@app.delete("/history", status_code=204, tags=["history"])
def clear_history(calc: Calculator = Depends(get_calculator)) -> None:
        """Clear the computation history."""
        calc.clear_history()

#uvicorn main:app --reload 

