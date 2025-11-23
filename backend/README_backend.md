# Backend (FastAPI)

Ovo je složeniji kostur backenda za ESG aplikaciju.

Sadrži:
- osnovne modele (Company, ReportingPeriod, Activity, EmissionFactor)
- servise za izračun emisija
- API rute za kreiranje poduzeća, upravljanje faktorima emisije i izračun emisija (ručni i "auto")

Ključne rute:
- POST /api/v1/companies, GET /api/v1/companies
- POST /api/v1/emission-factors, GET /api/v1/emission-factors
- POST /api/v1/emissions/calculate, POST /api/v1/emissions/calculate-batch (klijent šalje ef_value)
- POST /api/v1/emissions/calculate-auto, POST /api/v1/emissions/calculate-batch-auto (EF se povlači iz tablice emission_factors)

Minimalni set kategorija (preporuka za 80% emisija):
- Scope 1: natural_gas (m3), company_car_petrol (l), company_car_diesel (l)
- Scope 2: electricity (kWh)
- Scope 3: business_travel_car (km), business_travel_air_short (km), business_travel_air_long (km), waste_mixed (kg)

Mapping za UI kategorije (label/scope/unit) nalazi se u JSON-u: backend/app/data/categories.json

## Pokretanje (lokalno)

1. Kreiraj i aktiviraj virtualno okruženje:

   python -m venv .venv
   source .venv/bin/activate   # Windows: .venv\Scripts\activate

2. Instaliraj pakete:

   pip install -r requirements.txt

3. Pokreni server:

   uvicorn app.main:app --reload

4. Otvori u pregledniku:

   http://127.0.0.1:8000/docs

## Seed emission faktora

Da napuniš tablicu minimalnim faktorima, pokreni:

   py -m app.scripts.seed_emission_factors
