"""
Pydantic models defining the API's request and response contracts.
"""
from pydantic import BaseModel, Field
from calculator import OperationRegistry

class ComputeRequest(BaseModel):
    operation: str = Field (
        ...,
        description = "Registered operation key, e.g 'add', 'multiply'",
        examples = ["multiply"],
    )
    a: float = Field(..., description="First operand.")
    b: float = Field(0.0,
                     description="Second operand. Ignored by single \
                        operand strategies such as sqrt")
    
class ComputeResponse(BaseModel):
    operation: str 
    symbol: str 
    a: float 
    b: float
    result: float 

class HistoryEntry(BaseModel):
    record: str 

class HistoryResponse(BaseModel): 
    entries: list[HistoryEntry]

class OperationListResponse(BaseModel):
    operations: list[str]

class ErrorReponse(BaseModel):
    detail: str
    