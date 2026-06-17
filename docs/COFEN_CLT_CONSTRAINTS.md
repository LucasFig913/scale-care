# 🔒 Restrições COFEN & CLT - Referência Técnica

## 📌 Propósito

Este documento serve como referência técnica para implementação do OR-Solver.  
**Cada restrição deve ser implementada como um modelo Constraint no Google OR-Tools.**

---

## 🟢 COFEN (Conselho Federal de Enfermagem - Brasil)

### Hard Constraints (Não negociáveis)

#### 1. Limite de Horas Semanais
- **Regra**: Máximo 44 horas por semana
- **Fórmula**: ∑(horas_turno) por staff ≤ 44h/semana
- **Violação**: Multa administrativa + risco processual
- **Implementação OR-Tools**:
```python
for staff_id in staff_list:
    weekly_hours = sum(shift.duration for shift in assigned_shifts[staff_id])
    solver.Add(weekly_hours <= 44)
```

#### 2. Intervalo Mínimo Entre Turnos
- **Regra**: Mínimo 8 horas entre fim de turno e início do próximo
- **Fórmula**: start_turno_n+1 - end_turno_n ≥ 8h
- **Violação**: Fadiga, erro médico, nulidade de contrato
- **Implementação**:
```python
for staff_id in staff_list:
    shifts = sorted(assigned_shifts[staff_id], key=lambda s: s.start_time)
    for i in range(len(shifts)-1):
        interval = (shifts[i+1].start_time - shifts[i].end_time).hours
        solver.Add(interval >= 8)
```

#### 3. Máximo de Turnos Consecutivos
- **Regra**: Máximo 6 turnos consecutivos SEM folga
- **Fórmula**: Sequência de turnos ≤ 6 antes de folga obrigatória
- **Violação**: Violação de direitos trabalhistas
- **Implementação**:
```python
for staff_id in staff_list:
    for window_start in range(days_in_schedule):
        consecutive_shifts = count_consecutive_shifts(
            staff_id, window_start, window_start + 6
        )
        solver.Add(consecutive_shifts <= 6)
```

#### 4. Folga Semanal Obrigatória
- **Regra**: Mínimo 1 dia (24h) de folga por semana
- **Fórmula**: ∃ dia sem turnos | semana
- **Violação**: Processamento administrativo
- **Implementação**:
```python
for staff_id in staff_list:
    for week_start in range(0, total_days, 7):
        days_off = sum(1 for day in range(week_start, week_start+7)
                       if not has_shift(staff_id, day))
        solver.Add(days_off >= 1)
```

#### 5. Duração Máxima de Turno
- **Regra**: Máximo 12 horas por turno (exceto compensação)
- **Fórmula**: turno.duration ≤ 12h
- **Exceção**: Turnos compensados documentados
- **Violação**: Desvio de função
- **Implementação**:
```python
for shift in shifts:
    solver.Add(shift.end_time - shift.start_time <= 12)
```

#### 6. Preferência de Jornada
- **Regra**: Documentar preferência por turno diurno
- **Nota**: Soft constraint (pode ser negociado)
- **Implementação**: Ver Soft Constraints

---

## 🟠 CLT (Consolidação das Leis do Trabalho - Brasil)

### Hard Constraints (Obrigatórias)

#### 1. Limite Jornada Diária
- **Regra**: Máximo 8 horas por dia
- **Fórmula**: ∑(horas_dia) ≤ 8h/dia (exceto compensação documentada)
- **Exceção**: Acordo coletivo (turnos 12x36)
- **Violação**: Multa por hora extra não paga
- **Implementação**:
```python
for staff_id in staff_list:
    for day in range(total_days):
        daily_hours = sum(shift.duration for shift in shifts_day)
        solver.Add(daily_hours <= 8)
        # Ou permitir > 8 com flag de compensação
```

#### 2. Intervalo para Refeição
- **Regra**: 1 hora de intervalo para jornada > 6 horas
- **Fórmula**: jornada > 6h → intervalo ≥ 1h
- **Exceção**: Setores específicos (UTI) com autorização
- **Violação**: Hora de intervalo computada como trabalho
- **Implementação**:
```python
for shift in shifts:
    if shift.duration > 6:
        solver.Add(shift.has_break == True)
        # Break é contabilizado fora da jornada
```

#### 3. Adicional Noturno
- **Regra**: +20% a 30% sobre base para trabalho entre 22h-5h
- **Fórmula**: 
  - Turno noturno = turno com ≥ 1 hora entre 22h-5h
  - Salário noturno = salário_base × 1.20 (mínimo)
- **Violação**: Débito salarial
- **Implementação** (Business Logic, não Solver):
```python
def calculate_night_bonus(shift, base_salary):
    is_night = any(22 <= hour < 5 for hour in shift.hours)
    if is_night:
        return base_salary * 1.20
    return base_salary
```

#### 4. Descanso Semanal Remunerado (DSR)
- **Regra**: Domingo e feriados como preferência (remunerado)
- **Fórmula**: Máximo 1 domingo/feriado trabalhado a cada 4 semanas
- **Violação**: Compensação em folga + adicional
- **Implementação**:
```python
for staff_id in staff_list:
    sundays_worked_month = count_sundays(assigned_shifts[staff_id])
    holidays_worked_month = count_holidays(assigned_shifts[staff_id])
    
    # Máximo 1 domingo + 1 feriado por mês
    solver.Add(sundays_worked_month <= 1)
    solver.Add(holidays_worked_month <= 1)
```

#### 5. Proibição de 7 Dias Consecutivos
- **Regra**: Impossível trabalhar 7 dias seguidos
- **Fórmula**: max_consecutive_workdays = 6
- **Violação**: Ilegal
- **Implementação**:
```python
for staff_id in staff_list:
    for window_start in range(total_days - 6):
        consecutive_work_days = count_work_days(
            staff_id, window_start, window_start + 7
        )
        solver.Add(consecutive_work_days <= 6)
```

---

## 🟡 SOFT CONSTRAINTS (Otimizáveis)

### Preferências Individuais

#### 1. Preferência de Horário
- **Tipo**: Soft constraint com peso
- **Descrição**: Profissional prefere turnos matutinos/vespertinos
- **Implementação**:
```python
solver.Maximize(
    sum(1 for shift in preferred_shifts if assigned[shift])
)
```

#### 2. Balanceamento de Turnos
- **Tipo**: Soft constraint
- **Descrição**: Distribuir equitativamente turnos entre staff
- **Objetivo**: Minimizar variância de horas/turno atribuído
- **Implementação**:
```python
avg_shifts = total_shifts / total_staff
for staff_id in staff_list:
    assigned_shifts[staff_id] ≈ avg_shifts (penalidade suave)
```

#### 3. Minimizar Horas Extras
- **Tipo**: Soft constraint
- **Objetivo**: Reduzir horas além de 40h/semana
- **Implementação**:
```python
for staff_id in staff_list:
    weekly_hours = sum(shift.duration)
    if weekly_hours > 40:
        extra_hours = weekly_hours - 40
        # Penalidade por hora extra
        solver.Minimize(extra_hours * cost_factor)
```

#### 4. Respeitar Bloqueios de Disponibilidade
- **Tipo**: Soft constraint (quase hard)
- **Descrição**: Staff marca data como indisponível
- **Implementação**:
```python
for unavailable_date in staff.unavailable_dates:
    solver.Add(
        sum(assignment[shift] 
            for shift in shifts_on_date(unavailable_date)) == 0,
        penalty=high  # Muito alto, mas negociável
    )
```

#### 5. Agrupar Dias de Folga
- **Tipo**: Soft constraint
- **Descrição**: Preferir folgas consecutivas (ex: 2 dias seguidos)
- **Objetivo**: Melhor recuperação, viagens
- **Implementação**:
```python
for staff_id in staff_list:
    for day_start in range(total_days - 1):
        # Penalidade baixa se dias consecutive off
        consecutive_off = (
            not has_shift(staff_id, day_start) and
            not has_shift(staff_id, day_start + 1)
        )
        solver.Maximize(consecutive_off)
```

---

## 🔧 Implementação Pattern (OR-Tools)

### Estrutura Recomendada

```python
from ortools.linear_solver import pywraplp

def create_scheduling_model():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    
    # === HARD CONSTRAINTS (Solver.Add com no penalty) ===
    
    # 1. Max 44h/week
    for staff_id in staff_list:
        weekly_hours = sum(shift.duration for shift in assigned[staff_id])
        solver.Add(weekly_hours <= 44, "max_hours_week")
    
    # 2. Min 8h between shifts
    for staff_id in staff_list:
        for i, shift in enumerate(assigned[staff_id]):
            if i + 1 < len(assigned[staff_id]):
                next_shift = assigned[staff_id][i + 1]
                interval = next_shift.start - shift.end
                solver.Add(interval >= 8, "min_rest_hours")
    
    # 3. Max 12h per shift
    for shift in all_shifts:
        duration = shift.end - shift.start
        solver.Add(duration <= 12, "max_shift_duration")
    
    # === SOFT CONSTRAINTS (Solver.Maximize/Minimize com weights) ===
    
    # 1. Preferências
    preference_satisfaction = sum(
        1 for shift in all_shifts 
        if shift in staff[shift.staff_id].preferred_shifts
    )
    solver.Maximize(preference_satisfaction)
    
    # 2. Balanceamento
    avg_shifts = len(all_shifts) / len(staff_list)
    balance_penalty = sum(
        abs(len(assigned[s]) - avg_shifts) for s in staff_list
    )
    solver.Minimize(balance_penalty * 10)  # Lower weight
    
    # Resolver
    status = solver.Solve()
    return status, solver
```

---

## 📋 Checklist de Implementação

### Fase 1 - MVP (Restrições Básicas)
- [ ] COFEN #1: Max 44h/week
- [ ] COFEN #2: Min 8h between shifts
- [ ] COFEN #5: Max 12h/shift
- [ ] CLT #5: Max 6 consecutive workdays
- [ ] CLT #4: DSR (Domingos/feriados)

### Fase 2 - Full COFEN/CLT
- [ ] COFEN #3: Max 6 consecutive shifts
- [ ] COFEN #4: Min 1 day off/week
- [ ] CLT #1: Max 8h/day
- [ ] CLT #2: Intervalo (1h for >6h shift)
- [ ] CLT #3: Night bonus calculation

### Fase 3 - Soft Constraints
- [ ] Soft #1: Staff preferences
- [ ] Soft #2: Shift balancing
- [ ] Soft #3: Minimize extras
- [ ] Soft #4: Respect unavailability
- [ ] Soft #5: Group consecutive days off

---

## 📞 Referências Legais

- **COFEN**: http://www.cofen.gov.br (Decisões, Resoluções)
- **CLT**: Lei 5.452/1943 (Consolidação das Leis do Trabalho)
- **Portaria MTb**: Regulamentações específicas do Ministério do Trabalho

---

**Versão**: 1.0  
**Data**: 2026-06-16  
**Status**: Pronto para Implementação  
**Próxima Atualização**: Após Fase 1 MVP completar
