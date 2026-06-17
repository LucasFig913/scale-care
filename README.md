# 🏥 ScaleCare - Sistema de Otimização de Escalas Hospitalares

> **Inteligência Matemática ao serviço do Real Hospital Português**

Powered by **Google OR-Tools** | Jornada de Inovação FENSG & RHP

---

## 📌 Sobre o Projeto

ScaleCare é uma solução B2B SaaS que resolve o **Nurse Scheduling Problem** (clássico em Pesquisa Operacional) usando **Constraint Programming** com Google OR-Tools.

### O Desafio
O Real Hospital Português precisa alocar **centenas de profissionais de enfermagem** em turnos respeitando:
- Regras **rígidas** (COFEN/CLT): Máximo 44h/semana, mínimo 8h entre turnos, etc.
- Preferências **individuais**: Horários preferidos, disponibilidades
- Otimizações **organizacionais**: Minimizar extras, distribuir equitativamente, evitar fadiga

**Solução Manual**: Impossível com dezenas de restrições legais → Erros, multas trabalhistas, burnout

**Solução ScaleCare**: Gerar escalas **conformes** em **segundos** com máxima satisfação

---

## 🎯 Objetivo deste Protótipo

Validar o conceito técnico com:
- ✅ 1 departamento (Enfermaria geral)
- ✅ 1 semana de escalas
- ✅ 5-10 profissionais
- ✅ Restrições COFEN/CLT básicas
- ✅ API funcional + Frontend mínimo
- ✅ Tempo: 2-10 semanas | Esforço: 420-560 horas

Veja [PLAN.md](PLAN.md) para detalhes completos.

---

## 🏗️ Arquitetura

### Stack Tecnológico

```
┌─────────────────────────────────────────┐
│         Frontend (React + TS)           │
│     Dashboard | Gestão | Relatórios     │
└────────────────┬────────────────────────┘
                 │ REST API + WebSocket
┌────────────────▼────────────────────────┐
│    Backend (FastAPI + Python)           │
│  ┌──────────────────────────────────┐   │
│  │  OR-Solver Engine (Google Tools) │   │
│  │  - Hard Constraints              │   │
│  │  - Soft Constraints              │   │
│  │  - Validation                    │   │
│  └──────────────────────────────────┘   │
│                                         │
│  ┌──────────────────────────────────┐   │
│  │  Data Layer (SQLAlchemy)         │   │
│  │  - Profissionais                 │   │
│  │  - Turnos, Restrições            │   │
│  │  - Escalas Geradas               │   │
│  └──────────────────────────────────┘   │
└────────────────┬────────────────────────┘
                 │ SQL
┌────────────────▼────────────────────────┐
│   Database (PostgreSQL + Redis)         │
│   - Dados transacionais                 │
│   - Cache de escalas                    │
└─────────────────────────────────────────┘
```

### Componentes Principais

| Componente | Descrição | Tech Stack |
|-----------|-----------|-----------|
| **OR-Solver** | Núcleo de otimização de escalas | Google OR-Tools (Python) |
| **Data Layer** | Persistência e gestão de dados | PostgreSQL + SQLAlchemy |
| **API REST** | Endpoints para CRUD e geração | FastAPI |
| **Frontend Dashboard** | UI para visualização e gestão | React 18 + TypeScript |
| **Validador** | Conformidade com COFEN/CLT | Python validators |
| **Notificações** | Alertas em tempo real | WebSocket + Redis |

---

## 🚀 Como Começar

### Pré-requisitos
- Python 3.11+
- Node.js 18+
- Docker 24+ (recomendado)
- PostgreSQL 15+ (ou via Docker)

### Setup Rápido (Docker Compose)

```bash
# Clone ou abra a pasta
cd scale-care

# Inicie os serviços
docker-compose up -d

# Backend estará em: http://localhost:8000
# Frontend estará em: http://localhost:3000
# Docs API em: http://localhost:8000/docs
```

### Setup Manual

#### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # ou venv\Scripts\activate (Windows)
pip install -r requirements.txt
uvicorn app.main:app --reload
```

#### Frontend
```bash
cd frontend
npm install
npm run dev
```

---

## 📋 Fases de Desenvolvimento

| Fase | Duração | Objetivo | Status |
|------|---------|----------|--------|
| 1️⃣ **MVP** | 2 sem | Validar conceito (1 depto, simples) | ⏳ Próxima |
| 2️⃣ **Core** | 3 sem | OR-Solver completo + API | ⏳ Pendente |
| 3️⃣ **Frontend** | 2 sem | Dashboard profissional | ⏳ Pendente |
| 4️⃣ **Testing** | 2 sem | Testes + Otimizações | ⏳ Pendente |
| 5️⃣ **Deploy** | 1 sem | Produção + Demo | ⏳ Pendente |

Veja [PLAN.md](PLAN.md) para roadmap detalhado.

---

## 🔒 Restrições Implementadas

### Hard Constraints (Conformidade 100%)

**COFEN**
- ✅ Máximo 44 horas por semana
- ✅ Mínimo 8 horas entre turnos (descanso)
- ✅ Máximo 6 turnos consecutivos
- ✅ Mínimo 1 folga por semana

**CLT**
- ✅ Máximo 8 horas por dia
- ✅ 1 hora intervalo para jornada > 6h
- ✅ Adicional noturno (20-30%)
- ✅ DSR (Descanso Semanal Remunerado)

### Soft Constraints (Otimizáveis)
- 🎯 Preferências de horários
- 🎯 Distribuição equitativa
- 🎯 Minimizar horas extras
- 🎯 Respeitar disponibilidades

---

## 📊 Modelo de Dados

```
Staff (Profissionais)
  ├─ ID, Nome, Especialidades
  ├─ Licença COFEN, Tipo Contrato
  └─ Status Ativo

Constraints (Restrições)
  ├─ Tipo: HARD / SOFT
  ├─ Categoria: COFEN / CLT / PREFERENCE
  └─ Prioridade (soft)

Shifts (Turnos)
  ├─ Data, Horário, Departamento
  ├─ Mínimo de profissionais
  └─ Especialidades requeridas

Schedule (Escalas Geradas)
  ├─ Data criação, período
  ├─ Status: DRAFT / APPROVED / PUBLISHED
  ├─ Score de validação (%)
  └─ Notas

ScheduleAssignment (Alocações)
  ├─ Schedule ↔ Staff ↔ Shift
  ├─ Status: ASSIGNED / CONFIRMED / REJECTED
  └─ Audit trail
```

---

## 📁 Estrutura de Pastas

```
scale-care/
├── backend/
│   ├── app/
│   │   ├── main.py                 # Entry point FastAPI
│   │   ├── config.py               # Configurações
│   │   ├── models/                 # SQLAlchemy models
│   │   ├── schemas/                # Pydantic schemas
│   │   ├── api/                    # Endpoints REST
│   │   ├── services/               # Lógica de negócio
│   │   ├── solvers/                # OR-Tools solver
│   │   └── database/               # DB config
│   ├── tests/                      # Testes unitários
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/
│   ├── src/
│   │   ├── pages/                  # Páginas (Dashboard, etc)
│   │   ├── components/             # Componentes reutilizáveis
│   │   ├── services/               # Chamadas API
│   │   ├── hooks/                  # Custom React hooks
│   │   └── types/                  # TypeScript types
│   ├── public/
│   ├── package.json
│   ├── vite.config.ts
│   └── Dockerfile
│
├── docker-compose.yml              # Compose para desenvolvimento
├── .github/
│   └── workflows/                  # CI/CD pipelines
├── docs/                           # Documentação
├── PLAN.md                         # Plano de execução
├── README.md                       # Este arquivo
└── summary.md                      # Sumário de conversas
```

---

## 🤝 API Endpoints (Fase 1 MVP)

```
# Profissionais
GET    /api/staff                    # Listar todos
POST   /api/staff                    # Criar novo
GET    /api/staff/{id}              # Detalhe
PUT    /api/staff/{id}              # Atualizar
DELETE /api/staff/{id}              # Deletar

# Turnos
GET    /api/shifts                   # Listar
POST   /api/shifts                   # Criar
GET    /api/shifts/{id}             # Detalhe

# Restrições
GET    /api/constraints              # Listar
POST   /api/constraints              # Criar

# Escalas (CORE)
POST   /api/schedules/generate       # Gerar nova escala
GET    /api/schedules/{id}          # Detalhe da escala
GET    /api/schedules/{id}/validate # Validar conformidade
POST   /api/schedules/{id}/export   # Exportar (PDF/Excel)

# Relatórios
GET    /api/analytics/report         # Dashboard analytics
```

Veja `backend/app/api/` para implementação completa.

---

## 📈 Métricas de Sucesso (MVP)

- ✅ Escala gerada em < 5 segundos (5-10 profissionais)
- ✅ 100% conformidade com restrições COFEN/CLT
- ✅ 90%+ satisfação de soft constraints
- ✅ API respondendo em < 200ms
- ✅ Frontend carregando em < 3 segundos

---

## 🔗 Recursos

- **Google OR-Tools**: https://developers.google.com/optimization
- **COFEN**: Conselho Federal de Enfermagem (Brasil)
- **CLT**: Consolidação das Leis do Trabalho
- **FastAPI**: https://fastapi.tiangolo.com/
- **React**: https://react.dev/

---

## 👥 Equipe

- **Especialista em Otimização**: OR-Tools / Algoritmos
- **Gestor da Saúde**: Regras COFEN & CLT
- **Dev Full Stack**: Arquitetura & Implementação
- **Gestor de Produto**: Estratégia & UX

---

## 📄 Licença

Proprietary - Real Hospital Português  
Desenvolvido para Jornada de Inovação FENSG & RHP

---

## 📞 Suporte

Para dúvidas sobre o projeto, consulte:
- 📖 [PLAN.md](PLAN.md) - Plano técnico detalhado
- 📝 [summary.md](summary.md) - Histórico de conversas
- 📚 `docs/` - Documentação adicional

---

**Última atualização**: 2026-06-16  
**Status**: 🟡 Planejamento Completo | Pronto para Implementação  
**Próxima etapa**: Fase 1 - MVP (Setup inicial)
