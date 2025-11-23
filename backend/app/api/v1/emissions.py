from typing import List, Dict
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ...db.session import get_db
from ...schemas.emissions import (
    ActivityInput,
    ActivityInputAuto,
    EmissionResult,
    BatchEmissionResult,
)
from ...services.emissions import (
    calculate_emission_single,
    calculate_emission_batch,
    calculate_emission_single_auto,
    calculate_emission_batch_auto,
)

router = APIRouter()


@router.post("/emissions/calculate", response_model=EmissionResult)
def calculate_emission(activity: ActivityInput, db: Session = Depends(get_db)):
    return calculate_emission_single(activity=activity, db=db)


@router.post("/emissions/calculate-batch", response_model=BatchEmissionResult)
def calculate_emission_batch_endpoint(
    activities: List[ActivityInput],
    db: Session = Depends(get_db),
):
    return calculate_emission_batch(activities=activities, db=db)


@router.post("/emissions/calculate-auto", response_model=EmissionResult)
def calculate_emission_auto(activity: ActivityInputAuto, db: Session = Depends(get_db)):
    try:
        return calculate_emission_single_auto(activity=activity, db=db)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/emissions/calculate-batch-auto", response_model=BatchEmissionResult)
def calculate_emission_batch_auto_endpoint(
    activities: List[ActivityInputAuto],
    db: Session = Depends(get_db),
):
    try:
        return calculate_emission_batch_auto(activities=activities, db=db)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
