from pydantic import BaseModel


class CompanyBase(BaseModel):
    name: str
    oib: str
    sector: str | None = None
    size: str | None = None


class CompanyCreate(CompanyBase):
    pass


class CompanyOut(CompanyBase):
    id: int

    class Config:
        orm_mode = True
