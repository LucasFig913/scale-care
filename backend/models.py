# backend/models.py
# Database Models (SQLAlchemy)
# Copy & Paste ready

from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

import os

# SQLite database (auto-creates in same folder, or /tmp if on Vercel)
db_url = 'sqlite:////tmp/scalecare.db' if os.environ.get('VERCEL') else 'sqlite:///scalecare.db'
engine = create_engine(db_url, echo=False, connect_args={'check_same_thread': False})


class Staff(Base):
    """Profissionais de enfermagem"""
    __tablename__ = "staff"
    
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    specialties = Column(String, default="geral")  # "enfermeiro_geral,uti"


class Shift(Base):
    """Turnos disponíveis para escalar"""
    __tablename__ = "shifts"
    
    id = Column(Integer, primary_key=True)
    date = Column(String, nullable=False)  # "2026-06-17"
    time_start = Column(Integer, nullable=False)  # 8 (8am)
    time_end = Column(Integer, nullable=False)  # 12 (12pm)
    department = Column(String, default="enfermaria")
    required_staff = Column(Integer, default=2)  # Mínimo de pessoas


class Schedule(Base):
    """Escala gerada"""
    __tablename__ = "schedules"
    
    id = Column(Integer, primary_key=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    compliance_score = Column(Float, default=100.0)  # 0-100%


class ScheduleAssignment(Base):
    """Alocação: Quem trabalha quando"""
    __tablename__ = "assignments"
    
    id = Column(Integer, primary_key=True)
    schedule_id = Column(Integer, nullable=False)
    staff_id = Column(Integer, nullable=False)
    shift_id = Column(Integer, nullable=False)
    assigned = Column(String, default="YES")  # "YES" ou "NO"


# Create all tables on startup
Base.metadata.create_all(engine)
print("✅ Database initialized")
