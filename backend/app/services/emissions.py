from typing import List, Dict
from sqlalchemy.orm import Session

from ..schemas.emissions import (
    ActivityInput,
    ActivityInputAuto,
    EmissionResult,
    BatchEmissionResult,
)
from ..models.emission_factor import EmissionFactor


def calculate_emission_single(activity: ActivityInput, db: Session) -> EmissionResult:
    co2e_value = activity.value * activity.ef_value

    return EmissionResult(
        company_id=activity.company_id,
        year=activity.year,
        scope=activity.scope,
        category=activity.category,
        unit=activity.unit,
        value=activity.value,
        ef_value=activity.ef_value,
        co2e=co2e_value,
    )


def get_ef_for_activity(db: Session, scope: int, category: str, unit: str) -> float:
    ef = (
        db.query(EmissionFactor)
        .filter(
            EmissionFactor.scope == scope,
            EmissionFactor.category == category,
            EmissionFactor.unit_input == unit,
        )
        .first()
    )
    if not ef:
        raise ValueError(
            f"Nema definiranog faktora emisije za scope={scope}, category={category}, unit={unit}."
        )
    return ef.ef_value


def calculate_emission_single_auto(activity: ActivityInputAuto, db: Session) -> EmissionResult:
    ef_value = get_ef_for_activity(
        db=db,
        scope=activity.scope,
        category=activity.category,
        unit=activity.unit,
    )
    co2e_value = activity.value * ef_value

    return EmissionResult(
        company_id=activity.company_id,
        year=activity.year,
        scope=activity.scope,
        category=activity.category,
        unit=activity.unit,
        value=activity.value,
        ef_value=ef_value,
        co2e=co2e_value,
    )


def calculate_emission_batch(
    activities: List[ActivityInput],
    db: Session,
) -> BatchEmissionResult:
    results: List[EmissionResult] = []
    aggregate_by_scope: Dict[int, float] = {}

    for act in activities:
        res = calculate_emission_single(activity=act, db=db)
        results.append(res)
        aggregate_by_scope[res.scope] = aggregate_by_scope.get(res.scope, 0.0) + res.co2e

    return BatchEmissionResult(
        results=results,
        aggregate_by_scope=aggregate_by_scope,
    )


def calculate_emission_batch_auto(
    activities: List[ActivityInputAuto],
    db: Session,
) -> BatchEmissionResult:
    results: List[EmissionResult] = []
    aggregate_by_scope: Dict[int, float] = {}

    for act in activities:
        res = calculate_emission_single_auto(activity=act, db=db)
        results.append(res)
        aggregate_by_scope[res.scope] = aggregate_by_scope.get(res.scope, 0.0) + res.co2e

    return BatchEmissionResult(
        results=results,
        aggregate_by_scope=aggregate_by_scope,
    )
