from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ...db.session import get_db
from ...schemas.company import CompanyCreate, CompanyOut
from ...models.company import Company

router = APIRouter()


@router.post("/companies", response_model=CompanyOut)
def create_company(company_in: CompanyCreate, db: Session = Depends(get_db)):
    company = Company(
        name=company_in.name,
        oib=company_in.oib,
        sector=company_in.sector,
        size=company_in.size,
    )
    db.add(company)
    db.commit()
    db.refresh(company)
    return company


@router.get("/companies", response_model=List[CompanyOut])
def list_companies(db: Session = Depends(get_db)):
    companies = db.query(Company).all()
    return companies
