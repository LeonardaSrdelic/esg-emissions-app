from pydantic import BaseModel


class EmissionFactorBase(BaseModel):
    scope: int
    category: str
    unit_input: str
    ef_value: float
    source: str | None = None


class EmissionFactorCreate(EmissionFactorBase):
    pass


class EmissionFactorOut(EmissionFactorBase):
    id: int

    class Config:
        orm_mode = True
