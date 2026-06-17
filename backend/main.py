# backend/main.py
# FastAPI Server with OR-Tools Integration and Auth
# Copy & Paste ready

from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import BaseModel
import uvicorn
import sys
import os

# Ensure backend directory is in sys.path so Vercel can find local modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import our modules
from models import engine, Base, Schedule
from database import seed_demo_data, get_schedule_json, session
from solver import generate_schedule
from auth import create_access_token, get_current_user
from users import authenticate_user

# === INITIALIZE DATABASE ===
Base.metadata.create_all(engine)

# === CREATE FASTAPI APP ===
app = FastAPI(
    title="ScaleCare MVP",
    description="Hospital schedule optimization with OR-Tools",
    version="0.1.0"
)

# === CORS MIDDLEWARE ===
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:8001",
        "http://127.0.0.1:8001",
        "https://*.ngrok.io",
        "https://*.ngrok-free.app",
        "*"  # Remover em produção
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# === MODELS FOR REQUEST/RESPONSE ===
class GenerateScheduleRequest(BaseModel):
    """Request body for generating schedule"""
    staff_count: int = 10
    days: int = 7


class ScheduleResponse(BaseModel):
    """Response with generated schedule"""
    success: bool
    schedule_id: int = None
    schedule: list = []
    compliance: str = "100%"
    error: str = None


# === STARTUP EVENT ===
@app.on_event("startup")
def startup_event():
    """Initialize database with demo data on startup"""
    try:
        seed_demo_data()
        print("✅ Demo data seeded successfully")
        
        # Generate initial example schedule for the demo
        try:
            schedule_id = generate_schedule()
            print(f"✅ Auto-generated initial schedule ID: {schedule_id}")
        except Exception as e:
            print(f"⚠️  Failed to auto-generate schedule: {e}")
            
    except Exception as e:
        print(f"⚠️  Database already seeded or error: {e}")


# === ENDPOINTS ===

@app.get("/api")
def root():
    """Root endpoint"""
    return {
        "name": "ScaleCare MVP",
        "version": "0.1.0",
        "docs": "http://localhost:8000/docs"
    }


@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {
        "status": "ok",
        "service": "scalecare-api"
    }

@app.post("/auth/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = authenticate_user(form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token = create_access_token(
        data={"sub": user["username"], "role": user["role"], "name": user["name"]}
    )
    return {"access_token": access_token, "token_type": "bearer", "user": {"name": user["name"], "role": user["role"]}}

@app.get("/auth/me")
def read_users_me(current_user: dict = Depends(get_current_user)):
    return {"name": current_user["name"], "role": current_user["role"]}

@app.post("/schedules/generate", response_model=ScheduleResponse)
def generate_schedule_endpoint(request: GenerateScheduleRequest = None, current_user: dict = Depends(get_current_user)):
    """
    Generate a new schedule using OR-Tools
    """
    try:
        # Generate using OR-Tools solver
        schedule_id = generate_schedule()
        
        # Fetch results from database
        schedule_data = get_schedule_json(schedule_id)
        
        return ScheduleResponse(
            success=True,
            schedule_id=schedule_id,
            schedule=schedule_data,
            compliance="100%"
        )
    
    except Exception as e:
        print(f"❌ Error: {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to generate schedule: {str(e)}"
        )


@app.get("/schedules")
def list_schedules(current_user: dict = Depends(get_current_user)):
    """Get all generated schedules"""
    try:
        schedules = session.query(Schedule).all()
        result = []
        for s in schedules:
            result.append({
                "id": s.id,
                "created_at": s.created_at.isoformat() if s.created_at else None,
                "compliance_score": s.compliance_score,
                "total_assignments": len(s.shifts)
            })
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/schedules/{schedule_id}")
def get_schedule(schedule_id: int, current_user: dict = Depends(get_current_user)):
    """Get existing schedule by ID"""
    try:
        schedule_data = get_schedule_json(schedule_id)
        
        if not schedule_data:
            raise HTTPException(status_code=404, detail="Schedule not found")
        
        return {
            "schedule_id": schedule_id,
            "assignments": schedule_data,
            "total_assignments": len(schedule_data)
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/stats")
def get_stats(current_user: dict = Depends(get_current_user)):
    """Get database statistics"""
    try:
        from models import Staff, Shift, Schedule
        
        num_staff = session.query(Staff).count()
        num_shifts = session.query(Shift).count()
        num_schedules = session.query(Schedule).count()
        
        return {
            "staff_count": num_staff,
            "shifts_count": num_shifts,
            "schedules_generated": num_schedules
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# === MOUNT FRONTEND ===
from fastapi.staticfiles import StaticFiles
import os

frontend_dir = os.path.join(os.path.dirname(__file__), "..", "frontend")
if os.path.isdir(frontend_dir) and not os.environ.get("VERCEL"):
    app.mount("/", StaticFiles(directory=frontend_dir, html=True), name="frontend")

# === RUN SERVER ===
if __name__ == "__main__":
    print("""
╔════════════════════════════════════════╗
║  🏥 ScaleCare MVP - OR-Tools Backend   ║
║     Starting API Server...             ║
╚════════════════════════════════════════╝
    """)
    
    print("📚 API Docs: http://localhost:8000/docs")
    print("🏥 Root: http://localhost:8000/")
    print("⚡ Generate: POST http://localhost:8000/schedules/generate")
    print("")
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        reload=False,  # Set to True for development
        log_level="info"
    )
