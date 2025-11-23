from sqlalchemy import Column, Integer, String
from ..db.session import Base


class Company(Base):
    __tablename__ = "companies"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    oib = Column(String, unique=True, index=True, nullable=False)
    sector = Column(String, nullable=True)  # NACE šifra ili opis
    size = Column(String, nullable=True)    # npr. "SME", "large"
