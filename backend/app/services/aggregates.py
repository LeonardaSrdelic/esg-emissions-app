from typing import Dict, Tuple
from sqlalchemy.orm import Session
from sqlalchemy import func

from ..models.reporting_period import ReportingPeriod
from ..models.activity import Activity
from ..models.emission_factor import EmissionFactor


def get_aggregates_for_company_year(
    db: Session,
    company_id: int,
    year: int,
) -> Tuple[Dict[int, float], float, Dict[str, float]]:
    """
    Računa emisije po scopeu i kategorijama za zadanu firmu i godinu.

    Vraća:
      by_scope: dict {scope: co2e}
      total: ukupne emisije
      by_category: dict {category: co2e}
    """
    query = (
        db.query(
            Activity.scope.label("scope"),
            Activity.category.label("category"),
            func.sum(Activity.value * EmissionFactor.ef_value).label("co2e"),
        )
        .join(
            ReportingPeriod,
            Activity.reporting_period_id == ReportingPeriod.id,
        )
        .join(
            EmissionFactor,
            (
                (EmissionFactor.scope == Activity.scope)
                & (EmissionFactor.category == Activity.category)
                & (EmissionFactor.unit_input == Activity.unit)
            ),
        )
        .filter(
            ReportingPeriod.company_id == company_id,
            ReportingPeriod.year == year,
        )
        .group_by(Activity.scope, Activity.category)
    )

    rows = query.all()

    by_scope: Dict[int, float] = {}
    by_category: Dict[str, float] = {}
    total = 0.0

    for scope, category, co2e in rows:
        co2e_value = float(co2e or 0.0)
        total += co2e_value

        by_scope[scope] = by_scope.get(scope, 0.0) + co2e_value
        by_category[category] = by_category.get(category, 0.0) + co2e_value

    return by_scope, total, by_category
