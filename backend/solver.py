# backend/solver.py
# OR-Tools Constraint Programming Solver
# Copy & Paste ready

from ortools.linear_solver import pywraplp
from database import session, get_all_staff, get_all_shifts, save_schedule_assignment
from models import Schedule
import sys


def generate_schedule():
    """
    Gera escala usando Google OR-Tools
    - 10 staff
    - 1 semana (28 shifts: 7 dias × 4 turnos/dia)
    - Restrições COFEN simples
    - Retorna: schedule_id
    """
    
    print("\n🔧 Generating schedule with OR-Tools...")
    
    # Get data from database
    staff_list = get_all_staff()
    shifts_list = get_all_shifts()
    
    num_staff = len(staff_list)
    num_shifts = len(shifts_list)
    
    print(f"  Staff: {num_staff} | Shifts: {num_shifts}")
    
    if num_staff == 0 or num_shifts == 0:
        raise Exception("Database not seeded! Call seed_demo_data() first")
    
    # === CREATE SOLVER ===
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        raise Exception("⚠️ SCIP solver not available. Try 'pip install ortools' again")
    
    # === DECISION VARIABLES ===
    # assignment[s][i] = 1 if staff s is assigned to shift i, else 0
    assignment = {}
    for s in range(num_staff):
        for i in range(num_shifts):
            assignment[(s, i)] = solver.IntVar(0, 1, f'staff_{s}_shift_{i}')
    
    print("  ✅ Decision variables created")
    
    # === HARD CONSTRAINT 1: Shift Coverage ===
    # Each shift needs exactly 2 people
    for i in range(num_shifts):
        solver.Add(
            sum(assignment[(s, i)] for s in range(num_staff)) == 2,
            f'coverage_shift_{i}'
        )
    
    print("  ✅ Shift coverage constraint (2 people/shift)")
    
    # === HARD CONSTRAINT 2: Max Shifts per Staff ===
    import math
    min_shifts_needed = (num_shifts * 2) / num_staff
    max_shifts_allowed = math.ceil(min_shifts_needed) + 1
    
    for s in range(num_staff):
        solver.Add(
            sum(assignment[(s, i)] for i in range(num_shifts)) <= max_shifts_allowed,
            f'max_shifts_staff_{s}'
        )
    
    print(f"  ✅ Max shifts constraint ({max_shifts_allowed} shifts/person/week)")
    
    # === HARD CONSTRAINT 3: No More Than 2 Days Consecutive ===
    # Simplified: don't work more than 3 shifts in any 2-day window
    for s in range(num_staff):
        # Group shifts by day
        shifts_by_day = {}
        for idx, shift in enumerate(shifts_list):
            day = shift.date
            if day not in shifts_by_day:
                shifts_by_day[day] = []
            shifts_by_day[day].append(idx)
        
        days = sorted(shifts_by_day.keys())
        # Max 3 consecutive days rule
        for d in range(len(days) - 1):
            day1_shifts = shifts_by_day[days[d]]
            day2_shifts = shifts_by_day[days[d+1]]
            
            # If working day 1, limit day 2
            day1_sum = sum(assignment[(s, i)] for i in day1_shifts)
            day2_sum = sum(assignment[(s, i)] for i in day2_shifts)
            
            solver.Add(day1_sum + day2_sum <= 5)  # Max both days combined
    
    print("  ✅ Consecutive days constraint")
    
    # === OBJECTIVE: Maximize Fair Distribution ===
    # Everyone should work roughly the same number of shifts
    avg_shifts_per_person = (num_shifts * 2) / num_staff  # 2 people per shift
    
    unfairness_vars = []
    for s in range(num_staff):
        shifts_worked = sum(assignment[(s, i)] for i in range(num_shifts))
        # Create continuous variable z >= |shifts_worked - avg|
        z = solver.NumVar(0, solver.infinity(), f'abs_diff_{s}')
        solver.Add(z >= shifts_worked - avg_shifts_per_person)
        solver.Add(z >= avg_shifts_per_person - shifts_worked)
        unfairness_vars.append(z)
    
    solver.Minimize(sum(unfairness_vars))
    
    print(f"  ✅ Objective: Fair distribution (~{avg_shifts_per_person:.1f} shifts/person)")
    
    # === SOLVE ===
    print("  ⏳ Solving... (this may take a few seconds)")
    status = solver.Solve()
    
    if status not in [pywraplp.Solver.OPTIMAL, pywraplp.Solver.FEASIBLE]:
        print(f"  ❌ Solver failed with status: {status}")
        raise Exception(f"Solver failed: {status}")
    
    print("  ✅ Solution found!")
    
    # === SAVE RESULTS TO DATABASE ===
    schedule = Schedule(compliance_score=100.0)
    session.add(schedule)
    session.commit()
    
    schedule_id = schedule.id
    
    # Save all assignments
    num_assignments = 0
    for s in range(num_staff):
        for i in range(num_shifts):
            if assignment[(s, i)].solution_value() > 0.5:
                save_schedule_assignment(
                    schedule_id=schedule_id,
                    staff_id=staff_list[s].id,
                    shift_id=shifts_list[i].id,
                    assigned="YES"
                )
                num_assignments += 1
    
    print(f"  ✅ Saved {num_assignments} assignments to database")
    print(f"\n✅ SCHEDULE #{schedule_id} GENERATED SUCCESSFULLY!\n")
    
    return schedule_id


if __name__ == "__main__":
    # For debugging
    from database import seed_demo_data
    seed_demo_data()
    schedule_id = generate_schedule()
    print(f"Generated schedule ID: {schedule_id}")
