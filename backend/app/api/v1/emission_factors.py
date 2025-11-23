from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ...db.session import get_db
from ...models.emission_factor import EmissionFactor
from ...schemas.emission_factor import EmissionFactorCreate, EmissionFactorOut

router = APIRouter()


@router.post("/emission-factors", response_model=EmissionFactorOut)
def create_emission_factor(ef_in: EmissionFactorCreate, db: Session = Depends(get_db)):
    ef = EmissionFactor(
        scope=ef_in.scope,
        category=ef_in.category,
        unit_input=ef_in.unit_input,
        ef_value=ef_in.ef_value,
        source=ef_in.source,
    )
    db.add(ef)
    db.commit()
    db.refresh(ef)
    return ef


@router.get("/emission-factors", response_model=List[EmissionFactorOut])
def list_emission_factors(db: Session = Depends(get_db)):
    efs = db.query(EmissionFactor).all()
    return efs
