from typing import Dict, Any
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ...db.session import get_db
from ...services.aggregates import get_aggregates_for_company_year

router = APIRouter()


@router.get("/aggregates/{company_id}/{year}")
def get_aggregates(company_id: int, year: int, db: Session = Depends(get_db)) -> Dict[str, Any]:
    by_scope, total, by_category = get_aggregates_for_company_year(
        db=db,
        company_id=company_id,
        year=year,
    )

    if total == 0.0:
        raise HTTPException(
            status_code=404,
            detail="Za zadanu firmu i godinu nema evidentiranih aktivnosti.",
        )

    return {
        "company_id": company_id,
        "year": year,
        "total_emissions": total,
        "by_scope": by_scope,
        "by_category": by_category,
    }
