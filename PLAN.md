# ScaleCare - Plano de Execução do Protótipo Funcional

## 1. ANÁLISE DO PROJETO

### 1.1 Definição do Problema
- **Contexto**: Real Hospital Português aloca centenas de profissionais em turnos manualmente
- **Desafios**:
  - Conformidade com regras COFEN (Conselho Federal de Enfermagem) e CLT (Consolidação das Leis do Trabalho)
  - Risco de desorganização da grelha de horários (efeito dominó)
  - Equipe sobrecarregada, erros, burnout
  - Impossível resolver manualmente com dezenas de restrições

### 1.2 Solução Proposta
- **Tecnologia**: Google OR-Tools (Constraint Programming)
- **Abordagem Dual**:
  - **Hard Constraints**: Garantem 100% conformidade legal
  - **Soft Constraints**: Otimizam conforto e preferências
- **Resultados Esperados**:
  - Geração de escalas em segundos (vs. semanas)
  - Resolução em tempo real
  - Redução de fadiga, multas trabalhistas, horas extras

### 1.3 Público-Alvo
1. **Primário**: Enfermeiros gestores e supervisores (RHP)
2. **Secundário**: Equipe de enfermagem (validação de escalas)
3. **Escalabilidade**: Hospitais grandes, redes, laboratórios, indústria/logística

---

## 2. ARQUITETURA TÉCNICA

### 2.1 Stack Recomendado

```
Frontend:
- Framework: React.js (ou Vue.js)
- UI Library: Material-UI / Shadcn
- Charts: D3.js ou Chart.js (visualização de escalas)
- State Management: Redux / Zustand

Backend:
- Framework: Python FastAPI (ideal para OR-Tools)
- OR-Engine: Google OR-Tools (Python)
- Database: PostgreSQL (+ TimescaleDB para séries temporais)
- Cache: Redis (cache de escalas)
- API: RESTful + WebSocket (atualizações em tempo real)

Deployment:
- Docker + Docker Compose
- CI/CD: GitHub Actions / GitLab CI
- Cloud: AWS / Azure / GCP

```

### 2.2 Componentes Principais

#### Backend Core
1. **OR-Solver Engine**: Núcleo de otimização
   - Modelagem de restrições COFEN/CLT
   - Algoritmo de busca por satisfazibilidade
   - Tunning de parâmetros

2. **Data Layer**: Gestão de dados
   - Profissionais (ID, especialidade, disponibilidade)
   - Turnos (data, hora, setor, nível mínimo)
   - Restrições (legais, pessoais, preferências)
   - Histórico de escalas

3. **API REST**: Endpoints
   - `/schedules/generate` - Gerar nova escala
   - `/schedules/{id}/validate` - Validar conformidade
   - `/schedules/{id}/export` - Exportar (PDF/Excel)
   - `/constraints/list` - Listar restrições
   - `/staff/list` - Listar profissionais
   - `/analytics/report` - Relatórios de conformidade

4. **Serviço de Notificações**: Alertas em tempo real
   - WebSocket para atualizações live
   - Email/SMS de mudanças

#### Frontend
1. **Dashboard Principal**: Visualização de escalas
   - Calendário/Grelha de horários
   - Filtros por setor, profissional, turno
   - Status de conformidade visual

2. **Formulário de Restrições**: Cadastro de constraints
   - Hard Constraints (COFEN/CLT)
   - Soft Constraints (preferências)
   - Validação em tempo real

3. **Gestão de Profissionais**: CRUD
   - Cadastro de enfermeiros
   - Especialidades
   - Disponibilidades
   - Histórico

4. **Relatórios**: Analytics
   - Conformidade (%)
   - Horas extras vs. planejado
   - Fadiga por profissional
   - ROI (economia estimada)

5. **Simulação/Cenários**: "E-se" analytics
   - Testar diferentes configurações
   - Preview antes de confirmar

---

## 3. MODELO DE DADOS (ERD)

```
Staff (Profissionais)
├── id (PK)
├── name
├── specialties (enfermeiro generalista, pediatria, etc.)
├── license_cofen
├── contract_type (CLT, PJ, temporário)
└── active (boolean)

Constraints (Restrições)
├── id (PK)
├── type (HARD / SOFT)
├── category (COFEN / CLT / PREFERENCE)
├── description
├── priority (soft constraints)
└── active (boolean)

Shifts (Turnos)
├── id (PK)
├── date
├── start_time
├── end_time
├── department
├── min_staff
├── required_specialties
└── priority

Schedule (Escalas Geradas)
├── id (PK)
├── created_at
├── start_date
├── end_date
├── status (DRAFT / APPROVED / PUBLISHED)
├── validation_score (%)
├── generated_by (user_id)
└── notes

ScheduleAssignment (Alocações)
├── id (PK)
├── schedule_id (FK)
├── staff_id (FK)
├── shift_id (FK)
├── status (ASSIGNED / CONFIRMED / REJECTED)
└── created_at

StaffAvailability (Disponibilidades)
├── id (PK)
├── staff_id (FK)
├── date
├── available (boolean)
├── reason (justificativa)
└── created_at

ConstraintViolation (Violações Detectadas)
├── id (PK)
├── schedule_id (FK)
├── constraint_id (FK)
├── severity (HIGH / MEDIUM / LOW)
├── description
└── detected_at

```

---

## 4. FASES DE DESENVOLVIMENTO

### **FASE 1: MVP - Prototipagem (Semanas 1-2)**
**Objetivo**: Validar conceito com caso de uso simples

**Deliverables**:
- [ ] Projeto inicial (estrutura pastas)
- [ ] Banco de dados mínimo (Staff, Shifts, Constraints)
- [ ] API básica FastAPI (3-4 endpoints)
- [ ] OR-Solver simples (restrições COFEN básicas)
- [ ] Frontend mínimo (React com tabela estática)
- [ ] Docker setup

**Escopo Reduzido**:
- 1 departamento (Enfermaria geral)
- 1 semana de escalas
- 5-10 profissionais
- Restrições COFEN: max 44h/semana, min 8h entre turnos
- Restrições CLT: max 6 turnos/semana

**Estimativa**: 80-120 horas

---

### **FASE 2: Core Funcional (Semanas 3-5)**
**Objetivo**: Integração OR-Tools com BD + API completa

**Deliverables**:
- [ ] OR-Solver avançado (todas restrições COFEN/CLT)
- [ ] API REST completa (CRUD + generate + validate)
- [ ] Persistência de escalas
- [ ] Validação de conformidade automática
- [ ] Autenticação/Autorização (JWT)
- [ ] Logging e monitoramento

**Melhorias**:
- Múltiplos departamentos
- Múltiplas semanas
- 50+ profissionais
- Soft constraints (preferências)
- Relatórios básicos

**Estimativa**: 120-150 horas

---

### **FASE 3: Frontend Completo (Semanas 6-7)**
**Objetivo**: UI/UX profissional + interatividade

**Deliverables**:
- [ ] Dashboard com grelha de horários (React)
- [ ] Gestão de profissionais (CRUD)
- [ ] Cadastro de restrições (UI intuitiva)
- [ ] Visualização de validação
- [ ] Export para PDF/Excel
- [ ] Filtros e buscas
- [ ] Responsive design

**Estimativa**: 100-130 horas

---

### **FASE 4: Otimizações + Testing (Semanas 8-9)**
**Objetivo**: Performance, testes, edge cases

**Deliverables**:
- [ ] Testes unitários (Backend: 80%+ coverage)
- [ ] Testes de integração (OR-Solver)
- [ ] Testes E2E (Cypress/Playwright)
- [ ] Otimização de performance (BD indexing, cache)
- [ ] Tratamento de erros robusto
- [ ] Documentação API (Swagger)

**Estimativa**: 80-100 horas

---

### **FASE 5: Deploy + Demo (Semana 10)**
**Objetivo**: Ambiente produção + apresentação

**Deliverables**:
- [ ] CI/CD pipeline configurado
- [ ] Deploy em staging
- [ ] Load testing
- [ ] Dados de demo (Real Hospital Português)
- [ ] Documentação de usuário
- [ ] Vídeo demo

**Estimativa**: 40-60 horas

---

## 5. RESTRIÇÕES COFEN/CLT A IMPLEMENTAR

### Hard Constraints (Não negociáveis)

**COFEN**:
- [ ] Máximo 44 horas por semana
- [ ] Mínimo 8 horas entre turnos (descanso)
- [ ] Máximo 6 turnos consecutivos sem folga
- [ ] Mínimo 1 dia de folga por semana
- [ ] Máximo 12 horas por turno
- [ ] Jornada diurna preferida (documentado)

**CLT**:
- [ ] Máximo 8 horas por dia (exceto compensado)
- [ ] 1 hora de intervalo para jornada > 6h
- [ ] Adicional noturno 20-30% (entre 22h-5h)
- [ ] DSR (Descanso Semanal Remunerado) em domingo/feriado
- [ ] Proibido trabalhar 7 dias consecutivos

### Soft Constraints (Otimizáveis)

- [ ] Preferências de horários por profissional
- [ ] Distribuição equitativa de turnos
- [ ] Minimizar horas extras
- [ ] Respeitar bloqueios de disponibilidade
- [ ] Agrupar dias de folga

---

## 6. TECNOLOGIAS + VERSÕES

```
Backend:
- Python 3.11+
- FastAPI 0.100+
- SQLAlchemy 2.0+
- google-or-tools 9.7+
- PostgreSQL 15+
- Redis 7+
- Pydantic 2.0+

Frontend:
- Node.js 18+ / npm 9+
- React 18+
- TypeScript 5+
- Vite (build tool)
- Tailwind CSS / Material-UI
- React Query / SWR
- Axios

DevOps:
- Docker 24+
- Docker Compose 2.0+
- GitHub Actions
- pytest (testing)
- Black / pylint (code quality)
```

---

## 7. ESTRUTURA DE PASTAS

```
scale-care/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── api/
│   │   ├── services/
│   │   ├── solvers/
│   │   └── database/
│   ├── tests/
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── pages/
│   │   ├── components/
│   │   ├── services/
│   │   ├── hooks/
│   │   └── types/
│   ├── public/
│   ├── package.json
│   ├── vite.config.ts
│   └── Dockerfile
├── docker-compose.yml
├── .github/workflows/
├── docs/
├── PLAN.md
├── README.md
└── summary.md
```

---

## 8. TIMELINE ESTIMADA

| Fase | Duração | Horas | Status |
|------|---------|-------|--------|
| MVP | 2 sem | 80-120 | Próxima |
| Core | 3 sem | 120-150 | Pendente |
| Frontend | 2 sem | 100-130 | Pendente |
| Testing | 2 sem | 80-100 | Pendente |
| Deploy | 1 sem | 40-60 | Pendente |
| **TOTAL** | **10 semanas** | **420-560 horas** | |

**Equipe Recomendada**: 2-3 dev (1 backend + 1 frontend + 1 OR-specialist)

---

## 9. PRÓXIMOS PASSOS

1. ✅ Aprovar arquitetura
2. ⬜ Setup repositório Git + estrutura inicial
3. ⬜ Configurar Docker (PostgreSQL, Redis)
4. ⬜ Criar modelos de dados
5. ⬜ Implementar OR-Solver básico
6. ⬜ Primeiros endpoints API
7. ⬜ Frontend scaffold com React

---

**Criado em**: 2026-06-16  
**Status**: Pronto para implementação  
**Próxima Revisão**: Após Fase 1 completar
