from typing import List, Dict
from pydantic import BaseModel


class ActivityInput(BaseModel):
    company_id: int
    year: int
    scope: int
    category: str
    unit: str
    value: float
    ef_value: float


class ActivityInputAuto(BaseModel):
    company_id: int
    year: int
    scope: int
    category: str
    unit: str
    value: float


class EmissionResult(BaseModel):
    company_id: int
    year: int
    scope: int
    category: str
    unit: str
    value: float
    ef_value: float
    co2e: float

    class Config:
        orm_mode = True


class BatchEmissionResult(BaseModel):
    results: List[EmissionResult]
    aggregate_by_scope: Dict[int, float]
