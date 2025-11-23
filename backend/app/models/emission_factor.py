from sqlalchemy import Column, Integer, String, Float
from ..db.session import Base


class EmissionFactor(Base):
    __tablename__ = "emission_factors"

    id = Column(Integer, primary_key=True, index=True)
    scope = Column(Integer, nullable=False)
    category = Column(String, nullable=False)
    unit_input = Column(String, nullable=False)     # npr. "kWh"
    ef_value = Column(Float, nullable=False)        # npr. t CO2e po jedinici
    source = Column(String, nullable=True)         # npr. "IPCC 2006"
