from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.database import Base

class Business(Base):
    __tablename__ = "businesses"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    business_type = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

    data = relationship("UploadedData", back_populates="business")
    transactions = relationship("Transaction", back_populates="business")
    scenarios = relationship("Scenario", back_populates="business")

class UploadedData(Base):
    __tablename__ = "uploaded_data"

    id = Column(Integer, primary_key=True, index=True)
    business_id = Column(Integer, ForeignKey("businesses.id"))
    filename = Column(String)
    upload_type = Column(String)
    uploaded_at = Column(DateTime, default=datetime.utcnow)
    row_count = Column(Integer)

    business = relationship("Business", back_populates="data")

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    business_id = Column(Integer, ForeignKey("businesses.id"))
    date = Column(DateTime)
    item_name = Column(String)
    quantity = Column(Integer)
    unit_price = Column(Float)
    cost_price = Column(Float)

    business = relationship("Business", back_populates="transactions")

class Scenario(Base):
    __tablename__ = "scenarios"

    id = Column(Integer, primary_key=True, index=True)
    business_id = Column(Integer, ForeignKey("businesses.id"))
    name = Column(String)
    scenario_type = Column(String)
    input_params = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)

    business = relationship("Business", back_populates="scenarios")
    results = relationship("SimulationResult", back_populates="scenario")

class SimulationResult(Base):
    __tablename__ = "simulation_results"

    id = Column(Integer, primary_key=True, index=True)
    scenario_id = Column(Integer, ForeignKey("scenarios.id"))
    outcome_type = Column(String)
    predicted_value = Column(Float)
    confidence_low = Column(Float)
    confidence_high = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)

    scenario = relationship("Scenario", back_populates="results")
