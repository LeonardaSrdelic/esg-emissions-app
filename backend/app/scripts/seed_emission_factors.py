"""
Seed minimal emission factors set that covers >80% of typical SME emissions.
Run with:
    py -m app.scripts.seed_emission_factors
"""
from sqlalchemy.orm import Session

from ..db.session import SessionLocal, Base, engine
from ..models.emission_factor import EmissionFactor


# NOTE: ef_value is in t CO2e per unit.
SEED_FACTORS = [
    # Scope 1
    {"scope": 1, "category": "natural_gas", "unit_input": "m3", "ef_value": 0.0019, "source": "example_placeholder_natural_gas"},
    {"scope": 1, "category": "heating_oil", "unit_input": "l", "ef_value": 0.00268, "source": "example_placeholder_heating_oil"},
    {"scope": 1, "category": "lpg", "unit_input": "kg", "ef_value": 0.0015, "source": "example_placeholder_lpg"},
    {"scope": 1, "category": "company_car_petrol", "unit_input": "l", "ef_value": 0.00231, "source": "example_placeholder_petrol"},
    {"scope": 1, "category": "company_car_diesel", "unit_input": "l", "ef_value": 0.00268, "source": "example_placeholder_diesel"},
    {"scope": 1, "category": "company_car_cng", "unit_input": "kg", "ef_value": 0.0020, "source": "example_placeholder_cng"},
    # Scope 2
    {"scope": 2, "category": "electricity", "unit_input": "kWh", "ef_value": 0.000233, "source": "example_placeholder_electricity_mix"},
    {"scope": 2, "category": "district_heating", "unit_input": "kWh", "ef_value": 0.00018, "source": "example_placeholder_district_heat"},
    # Scope 3
    {"scope": 3, "category": "business_travel_car", "unit_input": "km", "ef_value": 0.00018, "source": "example_placeholder_business_car"},
    {"scope": 3, "category": "business_travel_air_short", "unit_input": "km", "ef_value": 0.00015, "source": "example_placeholder_air_short"},
    {"scope": 3, "category": "business_travel_air_long", "unit_input": "km", "ef_value": 0.00011, "source": "example_placeholder_air_long"},
    {"scope": 3, "category": "commuting", "unit_input": "km", "ef_value": 0.00015, "source": "example_placeholder_commuting_generic"},
    {"scope": 3, "category": "waste_mixed", "unit_input": "kg", "ef_value": 0.0005, "source": "example_placeholder_waste_mixed"},
    {"scope": 3, "category": "waste_paper", "unit_input": "kg", "ef_value": 0.001, "source": "example_placeholder_waste_paper"},
    {"scope": 3, "category": "purchased_goods_generic", "unit_input": "kg", "ef_value": 0.0025, "source": "example_placeholder_purchased_goods"},
]


def upsert_factor(session: Session, data: dict) -> None:
    existing = (
        session.query(EmissionFactor)
        .filter(
            EmissionFactor.scope == data["scope"],
            EmissionFactor.category == data["category"],
            EmissionFactor.unit_input == data["unit_input"],
        )
        .first()
    )
    if existing:
        # Update value/source if already present.
        existing.ef_value = data["ef_value"]
        existing.source = data["source"]
    else:
        session.add(EmissionFactor(**data))


def main() -> None:
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        for ef in SEED_FACTORS:
            upsert_factor(db, ef)
        db.commit()
        print(f"Seeded/updated {len(SEED_FACTORS)} emission factors.")
    finally:
        db.close()


if __name__ == "__main__":
    main()
