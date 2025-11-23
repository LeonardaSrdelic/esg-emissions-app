from fastapi import FastAPI
from .api.v1.emissions import router as emissions_router
from .api.v1.companies import router as companies_router
from .api.v1.emission_factors import router as emission_factors_router
from .api.v1.reports import router as reports_router
from .api.v1.aggregates import router as aggregates_router
from .db.session import Base, engine


def create_app() -> FastAPI:
    app = FastAPI(
        title="ESG Reports API",
        description="API za automatizirane ESG i emisijske izračune za poduzeća",
        version="0.1.0",
    )

    # Kreiranje baza/tablica (za demo koristi se SQLite)
    Base.metadata.create_all(bind=engine)

    @app.get("/health")
    def health_check():
        return {"status": "ok"}

    # API v1
    app.include_router(companies_router, prefix="/api/v1", tags=["companies"])
    app.include_router(emissions_router, prefix="/api/v1", tags=["emissions"])
    app.include_router(emission_factors_router, prefix="/api/v1", tags=["emission_factors"])
    app.include_router(reports_router, prefix="/api/v1", tags=["reports"])
    app.include_router(aggregates_router, prefix="/api/v1", tags=["aggregates"])

    return app


app = create_app()
