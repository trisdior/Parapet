"""
Protocol data models for database storage.
To be implemented with SQLAlchemy ORM.
"""

from sqlalchemy import Column, String, Float, Integer, DateTime, Boolean
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()


class Protocol(Base):
    """Protocol database model."""
    __tablename__ = "protocols"
    
    address = Column(String(255), primary_key=True)
    name = Column(String(255), nullable=True)
    tvl_usd = Column(Float, default=0)
    age_days = Column(Integer, default=0)
    last_scored = Column(DateTime, default=datetime.utcnow)
    score = Column(Integer, nullable=True)
    risk_level = Column(String(50), nullable=True)


class User(Base):
    """User database model."""
    __tablename__ = "users"
    
    id = Column(String(255), primary_key=True)
    email = Column(String(255), unique=True)
    plan = Column(String(50), default="free")
    subscribed_at = Column(DateTime, default=datetime.utcnow)
    stripe_customer_id = Column(String(255), nullable=True)
