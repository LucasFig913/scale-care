# 📑 ScaleCare - Índice de Documentação

## 🎯 Começar Aqui

1. **[README.md](README.md)** ← Comece aqui! Visão geral do projeto
2. **[PLAN.md](PLAN.md)** ← Plano técnico detalhado (9 seções)
3. **[summary.md](summary.md)** ← Histórico de conversas e decisões

---

## 📚 Documentação por Tópico

### 🏗️ Arquitetura & Design

| Documento | Seção | Conteúdo |
|-----------|-------|----------|
| PLAN.md | #2 Arquitetura Técnica | Stack recomendado, componentes principais |
| PLAN.md | #2.2 Componentes | Backend (OR-Solver, Data Layer, API), Frontend |
| PLAN.md | #3 Modelo de Dados | ERD com todas entidades e relacionamentos |
| README.md | Arquitetura | Diagrama visual da stack |

### 🗄️ Banco de Dados

| Documento | Detalhes |
|-----------|----------|
| PLAN.md #3 | Schema completo (Staff, Constraints, Shifts, Schedule, etc.) |
| backend/app/models/ | Implementação SQLAlchemy (criar) |

### 🤖 OR-Tools Solver

| Documento | Tópico |
|-----------|--------|
| PLAN.md #5 | Restrições COFEN/CLT a implementar |
| backend/app/solvers/ | Código do solver (criar) |
| docs/solver-guide.md | Guia técnico (criar) |

### 🌐 API REST

| Documento | Endpoints |
|-----------|-----------|
| README.md | Lista de endpoints fase 1 |
| backend/app/api/ | Implementação (criar) |
| Swagger UI | http://localhost:8000/docs (após deploy) |

### 🎨 Frontend

| Documento | Componentes |
|-----------|-------------|
| PLAN.md #2.2 | Descrição das páginas |
| frontend/src/ | Implementação (criar) |
| Figma | Design mockups (criar) |

### 📋 Restrições de Negócio

| Documento | Descrição |
|-----------|-----------|
| PLAN.md #5 | Hard Constraints (COFEN/CLT) |
| PLAN.md #5 | Soft Constraints (preferências) |
| backend/app/services/validators.py | Implementação (criar) |

### 📈 Fases de Desenvolvimento

| Fase | Duração | Link |
|------|---------|------|
| MVP | 2 sem | [PLAN.md #4 Fase 1](PLAN.md) |
| Core | 3 sem | [PLAN.md #4 Fase 2](PLAN.md) |
| Frontend | 2 sem | [PLAN.md #4 Fase 3](PLAN.md) |
| Testing | 2 sem | [PLAN.md #4 Fase 4](PLAN.md) |
| Deploy | 1 sem | [PLAN.md #4 Fase 5](PLAN.md) |

---

## 📂 Estrutura de Arquivos

```
scale-care/
├── README.md              ← COMECE AQUI
├── PLAN.md               ← Plano técnico (9 seções)
├── summary.md            ← Histórico conversas
├── INDEX.md              ← Este arquivo
│
├── backend/              ← Python FastAPI
│   ├── app/
│   │   ├── main.py           (criar)
│   │   ├── config.py         (criar)
│   │   ├── models/           (criar) - SQLAlchemy
│   │   ├── schemas/          (criar) - Pydantic
│   │   ├── api/              (criar) - Endpoints REST
│   │   ├── services/         (criar) - Lógica negócio
│   │   ├── solvers/          (criar) - OR-Tools
│   │   └── database/         (criar) - DB config
│   ├── tests/            (criar)
│   ├── requirements.txt   (criar)
│   └── Dockerfile        (criar)
│
├── frontend/             ← React + TypeScript
│   ├── src/
│   │   ├── pages/        (criar)
│   │   ├── components/   (criar)
│   │   ├── services/     (criar)
│   │   ├── hooks/        (criar)
│   │   ├── types/        (criar)
│   │   └── App.tsx       (criar)
│   ├── public/           (criar)
│   ├── package.json      (criar)
│   ├── vite.config.ts    (criar)
│   └── Dockerfile        (criar)
│
├── docs/                 ← Documentação extra
│   ├── solver-guide.md              (criar)
│   ├── cofen-clr-rules.md          (criar)
│   ├── api-reference.md             (criar)
│   └── deployment-guide.md          (criar)
│
├── docker-compose.yml    (criar) - PostgreSQL, Redis, Dev setup
├── .github/workflows/    (criar) - CI/CD pipelines
└── .gitignore           (criar)
```

---

## 🚀 Quick Reference

### Tecnologias Principais
- **Backend**: Python 3.11+ | FastAPI | Google OR-Tools | SQLAlchemy
- **Frontend**: Node 18+ | React 18 | TypeScript | Vite | Tailwind
- **Database**: PostgreSQL 15+ | Redis 7+
- **DevOps**: Docker | GitHub Actions

### Restrições Críticas (COFEN)
- Max 44h/week
- Min 8h between shifts
- Max 6 consecutive shifts
- Min 1 day off/week

### Restrições Críticas (CLT)
- Max 8h/day
- 1h break for >6h jornada
- Night bonus (20-30%)
- DSR (Sunday/holiday off)

### Endpoints Core (MVP)
```
POST   /api/schedules/generate     → Generate schedule
GET    /api/schedules/{id}        → Get schedule details
GET    /api/schedules/{id}/validate → Check compliance
POST   /api/staff                  → Add staff
GET    /api/constraints            → List rules
```

---

## 📊 Status de Implementação

### ✅ Concluído (Sessão 1)
- [x] Análise completa PDF
- [x] PLAN.md (plano detalhado 9 seções)
- [x] README.md (visão geral)
- [x] summary.md (histórico)
- [x] INDEX.md (este arquivo)
- [x] Repository memory notes

### ⏳ Próxima Fase (Sessão 2 - MVP Fase 1)
- [ ] Docker setup
- [ ] Backend scaffold (FastAPI basic)
- [ ] Database models (SQLAlchemy)
- [ ] OR-Solver boilerplate
- [ ] Frontend app skeleton
- [ ] Primeiros endpoints

### ⏱️ Fases Seguintes
- Fase 2: OR-Solver completo
- Fase 3: Frontend dashboard
- Fase 4: Testing & optimization
- Fase 5: Deploy to production

---

## 💡 Como Usar Este Índice

1. **Nova pessoa no projeto?** → Leia: README.md → PLAN.md
2. **Implementar backend?** → Veja: PLAN.md #2 + #3 + #5
3. **Implementar frontend?** → Veja: PLAN.md #2.2
4. **Dúvida sobre restrições?** → Consulte: PLAN.md #5 + summary.md
5. **Timeline & fases?** → Veja: PLAN.md #4 + #8
6. **Histórico de decisões?** → Leia: summary.md

---

## 📞 Contato & Suporte

- 📖 Documentação: Veja arquivos acima
- 🐛 Bugs/Issues: (criar no GitHub)
- 💬 Discussões: (criar discussions no GitHub)
- 📊 Status: Veja [summary.md](summary.md)

---

**Última atualização**: 2026-06-16  
**Versão**: 1.0 - Planning Complete  
**Próxima revisão**: Após Fase 1 MVP
