from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from ..db.session import Base


class Activity(Base):
    __tablename__ = "activities"

    id = Column(Integer, primary_key=True, index=True)
    reporting_period_id = Column(Integer, ForeignKey("reporting_periods.id"), nullable=False)

    scope = Column(Integer, nullable=False)        # 1, 2, 3
    category = Column(String, nullable=False)      # npr. "electricity", "stationary combustion"
    unit = Column(String, nullable=False)          # npr. "kWh", "l"
    value = Column(Float, nullable=False)          # količina aktivnosti

    reporting_period = relationship("ReportingPeriod", backref="activities")
