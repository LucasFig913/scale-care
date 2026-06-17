# backend/database.py
# Database operations (Seed + Query helpers)
# Copy & Paste ready

from sqlalchemy.orm import Session, sessionmaker
from models import engine, Base, Staff, Shift, Schedule, ScheduleAssignment
from datetime import datetime, timedelta

# Create session maker
SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)
session = SessionLocal()


def seed_demo_data():
    """Popula banco com dados de teste (10 staff, 1 semana)"""
    
    # Clear existing data
    session.query(ScheduleAssignment).delete()
    session.query(Schedule).delete()
    session.query(Shift).delete()
    session.query(Staff).delete()
    session.commit()
    
    print("🌱 Seeding demo data...")
    
    # 1. Create 10 staff members
    staff_list = []
    for i in range(1, 11):
        staff = Staff(
            name=f"Enfermeiro_{i}",
            specialties="geral,uti"
        )
        session.add(staff)
        staff_list.append(staff)
    
    session.commit()
    print(f"✅ Created {len(staff_list)} staff members")
    
    # 2. Create shifts for 7 days, 4 shifts/day = 28 shifts
    shift_list = []
    base_date = datetime.now()
    
    for day in range(7):
        date = (base_date + timedelta(days=day)).strftime("%Y-%m-%d")
        
        # 4 shifts per day: 8-12, 12-16, 16-20, 20-00
        for start_hour in [8, 12, 16, 20]:
            shift = Shift(
                date=date,
                time_start=start_hour,
                time_end=(start_hour + 4) % 24,
                department="enfermaria",
                required_staff=2  # Precisa de 2 pessoas por turno
            )
            session.add(shift)
            shift_list.append(shift)
    
    session.commit()
    print(f"✅ Created {len(shift_list)} shifts (7 days × 4 shifts/day)")
    
    return len(staff_list), len(shift_list)


def save_schedule_assignment(schedule_id, staff_id, shift_id, assigned="YES"):
    """Salva uma alocação no banco"""
    assignment = ScheduleAssignment(
        schedule_id=schedule_id,
        staff_id=staff_id,
        shift_id=shift_id,
        assigned=assigned
    )
    session.add(assignment)
    session.commit()
    return assignment


def get_schedule_json(schedule_id):
    """Retorna escala em JSON para API"""
    
    assignments = session.query(ScheduleAssignment).filter_by(
        schedule_id=schedule_id
    ).all()
    
    result = []
    for a in assignments:
        staff = session.query(Staff).filter_by(id=a.staff_id).first()
        shift = session.query(Shift).filter_by(id=a.shift_id).first()
        
        if staff and shift:
            result.append({
                "staff_id": a.staff_id,
                "staff_name": staff.name,
                "shift_id": a.shift_id,
                "date": shift.date,
                "time": f"{shift.time_start:02d}:00-{shift.time_end:02d}:00",
                "assigned": a.assigned == "YES"
            })
    
    return result


def get_all_staff():
    """Retorna todos os staff"""
    return session.query(Staff).all()


def get_all_shifts():
    """Retorna todos os turnos"""
    return session.query(Shift).all()


print("✅ Database module loaded")
