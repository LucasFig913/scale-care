# 🎯 ScaleCare - Estratégia de Execução e Cronograma

## Visão Geral Executiva

O **ScaleCare** é um Sistema de Otimização de Escalas Hospitalares que resolve o clássico **Nurse Scheduling Problem** (NP-Completo) usando **Constraint Programming com Google OR-Tools**.

**Objetivo do Protótipo**: Validar a solução técnica com caso de uso simplificado em **10 semanas** com equipe de **2-3 engenheiros**.

---

## 🎯 Objetivo Final (Após 10 Semanas)

```
Um sistema funcional que:
✅ Gera escalas em SEGUNDOS (vs semanas manuais)
✅ Garante 100% conformidade COFEN/CLT
✅ Otimiza satisfação dos profissionais
✅ Exporta para PDF/Excel
✅ Pronto para demo no RHP
```

---

## 📊 Fases Detalhadas

### FASE 1: MVP (Semanas 1-2) 🚀
**Objetivo**: Validar conceito com caso SIMPLÍSSIMO

#### Escopo Reduzido
- **1 departamento**: Enfermaria geral
- **1 semana**: Segunda-domingo
- **5-10 profissionais**: Amostra pequena
- **Restrições básicas**: Apenas COFEN essencial
- **Output**: Tabela com escala gerada

#### Deliverables
1. ✅ Projeto inicializado (Git + Docker setup)
2. ✅ Database schema (PostgreSQL 5 tabelas: Staff, Shifts, Constraints, Schedule, Assignments)
3. ✅ OR-Solver boilerplate com 2-3 restrições básicas
4. ✅ 3 endpoints API: POST generate, GET schedule, GET validate
5. ✅ Frontend mínimo (página estática com tabela)
6. ✅ Teste manual: Gerar 1 escala de 10 pessoas em < 5s

#### Recursos
- Tempo: 80-120 horas
- Equipe: 1-2 devs (1 backend OR-specialist + 1 frontend)
- Output: Docker images funcionais, API respondendo

#### Success Criteria
- [ ] Escala gerada em < 5 segundos
- [ ] 100% compliance com restrições COFEN (44h/week, 8h rest)
- [ ] API respondendo < 200ms
- [ ] Frontend carregando < 3s
- [ ] Docker compose levanta todo stack em 1 comando

**Quando fazer**: Semanas 1-2 (agosto 1-15, 2026)

---

### FASE 2: Core Solver Completo (Semanas 3-5) 🔧
**Objetivo**: Implementar OR-Solver profissional com todas restrições

#### Expansão de Escopo
- **Múltiplos departamentos**: Enfermaria, UTI, Pediatria
- **Múltiplas semanas**: 4 semanas planejadas
- **50+ profissionais**: Realismo maior
- **Todas restrições COFEN/CLT**: Hard + Soft constraints
- **Validação robusta**: Compliance 100% verificado

#### Deliverables
1. ✅ OR-Solver completo (COFEN #1-5, CLT #1-5)
2. ✅ Constraint validation engine
3. ✅ API REST completa (CRUD + analytics)
4. ✅ Database expanded (Availability, Violations, History)
5. ✅ Algoritmo de busca otimizado (timeouts, early termination)
6. ✅ Testes unitários solver (80%+ coverage)

#### Recursos
- Tempo: 120-150 horas
- Equipe: 1-2 devs (foco backend)
- Stack: FastAPI + OR-Tools + pytest

#### Success Criteria
- [ ] Solver executa em < 30s para 50 pessoas, 4 semanas
- [ ] 100% conformidade COFEN/CLT validada automaticamente
- [ ] 90%+ soft constraints satisfeitos (preferências)
- [ ] Zero violações de restrições hard
- [ ] API endpoints todos funcionando + Swagger docs

**Quando fazer**: Semanas 3-5 (agosto 20 - setembro 2, 2026)

---

### FASE 3: Frontend Dashboard (Semanas 6-7) 🎨
**Objetivo**: UI profissional para visualização e gestão

#### Componentes
1. Dashboard Principal
   - Calendário/grelha 7 dias
   - Visualização cores: staff, department, turno type
   - Filtros: departamento, staff, data

2. Gestão de Profissionais
   - CRUD enfermeiros
   - Especialidades, disponibilidades, restrições
   - Import CSV

3. Formulário de Restrições
   - UI para cadastrar hard/soft constraints
   - Validação em tempo real
   - Ativação/desativação

4. Relatórios
   - Conformidade (%) por staff/departamento
   - Horas extras acumuladas
   - Fadiga/saturação
   - ROI estimado

5. Simulação
   - "E-se" analytics
   - Testar cenários antes confirmar
   - Preview de impacto

#### Deliverables
1. ✅ React app scaffolding (Vite + TypeScript)
2. ✅ 5 páginas principais funcionando
3. ✅ Integração com API backend
4. ✅ UI responsiva (desktop + tablet)
5. ✅ Testes E2E (Cypress 5 fluxos)
6. ✅ Documentação de componentes

#### Recursos
- Tempo: 100-130 horas
- Equipe: 1-2 devs (foco frontend)
- Stack: React 18 + TypeScript + Tailwind + Axios

#### Success Criteria
- [ ] Todos componentes renderizando
- [ ] CRUD funcionando end-to-end
- [ ] API calls sem erros
- [ ] Responsivo em 1024px e 1920px
- [ ] Carrega em < 3s

**Quando fazer**: Semanas 6-7 (setembro 8-22, 2026)

---

### FASE 4: Testing & Optimization (Semanas 8-9) 🧪
**Objetivo**: Robustez, performance, qualidade

#### Testes
1. **Unitários**: Solver, validators, API
   - Backend: pytest 80%+ coverage
   - Focus: Restrições COFEN/CLT

2. **Integração**: API + Database + Solver
   - Fluxo completo: generate → validate → save → retrieve
   - Edge cases: 100+ staff, 10+ semanas

3. **E2E**: Frontend + Backend
   - Cypress: 5-10 cenários críticos
   - Simular usuário real no dashboard

4. **Performance**
   - Load test: 100 requests/s na API
   - Solver: 50 people, 4 weeks em < 30s
   - Database queries: < 100ms

#### Deliverables
1. ✅ Test coverage 80%+ (backend)
2. ✅ CI/CD pipeline (GitHub Actions)
3. ✅ Performance baselines documentados
4. ✅ Bug fixes da execução de testes
5. ✅ Database indexing otimizado
6. ✅ API response caching (Redis)
7. ✅ Documentação Swagger/OpenAPI

#### Recursos
- Tempo: 80-100 horas
- Equipe: 1-2 devs (QA + backend)
- Stack: pytest + Cypress + GitHub Actions

#### Success Criteria
- [ ] 80%+ test coverage
- [ ] Todos testes passando
- [ ] Load test 100 req/s OK
- [ ] Solver < 30s para 50 people
- [ ] CI/CD pipeline verde

**Quando fazer**: Semanas 8-9 (setembro 29 - outubro 13, 2026)

---

### FASE 5: Deploy & Demo (Semana 10) 🚀
**Objetivo**: Produção + apresentação

#### Atividades
1. Staging deployment
   - Docker + Docker Compose
   - PostgreSQL em staging
   - Redis cache
   - Environment variables

2. Load testing
   - Apache JMeter: 1000 requests
   - Monitorar CPU/memória
   - Identificar gargalos

3. Demo data setup
   - Dados do Real Hospital Português
   - 80+ enfermeiros reais
   - Rotina de 2-4 semanas
   - Departamentos múltiplos

4. Documentação
   - User guide (português)
   - Admin guide (setup, backup)
   - API documentation
   - Troubleshooting guide

5. Vídeo demo
   - 5-10 min showcasing features
   - Demonstrar geração em tempo real
   - Mostrar conformidade

#### Deliverables
1. ✅ App em staging URL
2. ✅ Load test report
3. ✅ Demo data populated
4. ✅ Documentação completa
5. ✅ Vídeo demo (YouTube)
6. ✅ Apresentação PowerPoint

#### Recursos
- Tempo: 40-60 horas
- Equipe: 1-2 devs (DevOps + demo prep)
- Stack: Docker, Kubernetes (opcional), monitoring

#### Success Criteria
- [ ] App accessible em staging
- [ ] Suporta 100 requests/s
- [ ] Demo data carregado
- [ ] Documentação completa
- [ ] Vídeo pronto

**Quando fazer**: Semana 10 (outubro 20-27, 2026)

---

## 📅 Timeline Gantt

```
Semana 1-2:    [MVP Solver & API]
Semana 3-5:    [===== Full Solver & Core ======]
Semana 6-7:    [======= Frontend Dashboard ==========]
Semana 8-9:    [==== Testing & Optimization ===]
Semana 10:     [Deploy & Demo]

Total: 10 semanas | 420-560 horas
```

---

## 👥 Alocação de Equipe

### Cenário 1: 2 Devs (Lean)
```
Dev 1 (Backend/OR-specialist)
├─ Fase 1: OR-Solver MVP + API skeleton
├─ Fase 2: Solver completo + Database
├─ Fase 4: Unit tests + Optimization
└─ Fase 5: Deploy

Dev 2 (Frontend)
├─ Fase 1: Frontend scaffold + display
├─ Fase 3: Dashboard + components
├─ Fase 4: E2E tests
└─ Fase 5: Demo video
```

### Cenário 2: 3 Devs (Ideal)
```
Dev 1 (Backend/OR-specialist)
└─ Temos: Solver, API, Database

Dev 2 (Frontend/Full-stack)
└─ Temos: Dashboard, UI components

Dev 3 (DevOps/QA)
└─ Temos: Testing, CI/CD, Deployment
```

---

## 💰 Estimativa de Esforço

| Fase | Horas Backend | Horas Frontend | Horas DevOps | Total |
|------|---------------|----------------|--------------|-------|
| 1 MVP | 50 | 30 | 10 | 90 |
| 2 Core | 90 | 20 | 10 | 120 |
| 3 Frontend | 20 | 110 | 5 | 135 |
| 4 Testing | 40 | 40 | 30 | 110 |
| 5 Deploy | 10 | 10 | 40 | 60 |
| **TOTAL** | **210** | **210** | **95** | **515** |

**Equivalente**: ~2.5 devs em 10 semanas | ~51 horas/semana total

---

## ⚠️ Riscos e Mitigação

| Risco | Impacto | Mitigação |
|-------|--------|----------|
| Complexidade OR-Solver | Alto | Usar templates Google OR-Tools, documentação technica pronta |
| Validação COFEN/CLT | Crítico | Documento COFEN_CLT_CONSTRAINTS.md com checklist |
| Performance com 100+ staff | Alto | Database indexing, cache Redis fase 4 |
| Integração ERP futuro | Médio | API REST agnóstica, não vinculada a ERP específico |
| Scope creep | Alto | Fases rigorosamente definidas, MVP super reduzido |

---

## 🎯 Success Metrics (MVP)

Após 10 semanas, sistema deve:

1. **Performance**
   - ✅ Gera escala 10 pessoas em < 5 segundos
   - ✅ Gera escala 50 pessoas em < 30 segundos
   - ✅ API responde < 200ms

2. **Conformidade**
   - ✅ 100% COFEN/CLT compliance
   - ✅ Zero hard constraint violations
   - ✅ 90%+ soft constraints satisfied

3. **Funcionalidade**
   - ✅ CRUD profissionais, turnos, restrições
   - ✅ Geração automática de escalas
   - ✅ Validação e exportação
   - ✅ Dashboard com visualizações

4. **Qualidade**
   - ✅ 80%+ test coverage
   - ✅ Documentação completa
   - ✅ Zero critical bugs em produção

5. **Demo
   - ✅ Apresentação ao RHP
   - ✅ Vídeo demonstrativo
   - ✅ Dados realistas carregados

---

## 📋 Checklist de Go-Live (Semana 10)

- [ ] Todos endpoints API implementados e testados
- [ ] Frontend funcionando e responsivo
- [ ] 80%+ test coverage atingido
- [ ] CI/CD pipeline verde
- [ ] Documentação de usuário pronta (PT)
- [ ] Documentação técnica pronta (EN)
- [ ] Performance baselines atingidos
- [ ] Demo data carregado (RHP)
- [ ] Vídeo demo pronto
- [ ] Apresentação PowerPoint pronta
- [ ] App em staging rodando sem erros
- [ ] Load test passou (100 req/s)

---

## 🚀 Próximos Passos (Imediato)

1. **Esta semana**:
   - [ ] Aprovação do plano
   - [ ] Setup repositório Git
   - [ ] Criar board Kanban (GitHub Projects)

2. **Próxima semana** (Fase 1 kickoff):
   - [ ] Docker setup (PostgreSQL, Redis)
   - [ ] Backend scaffold (FastAPI)
   - [ ] Database schema (SQLAlchemy)
   - [ ] OR-Solver hello world

3. **Semana 2** (Fase 1 finalização):
   - [ ] Primeiros 3 endpoints
   - [ ] Frontend mínimo
   - [ ] Teste end-to-end manual

---

## 📞 Responsabilidades

| Função | Responsável | Tarefas |
|--------|-------------|---------|
| **Tech Lead** | Backend Dev | Arquitetura, OR-Solver, Database |
| **Frontend Lead** | Frontend Dev | UI/UX, Dashboards, Componentes |
| **QA/DevOps** | DevOps Dev (se 3 pessoas) | Testing, CI/CD, Deployment |
| **Product Owner** | (Externo) | Validar requisitos, demo ao RHP |

---

## 📈 Como Medir Sucesso

```
Semana 3: ✅ MVP funcionando? SIM → Prosseguir
Semana 5: ✅ Solver satisfatório? SIM → Frontend
Semana 7: ✅ UI usável? SIM → Testes
Semana 9: ✅ Testes 80%? SIM → Deploy
Semana 10: ✅ Pronto para demo? SIM → Success!
```

---

**Documento criado**: 2026-06-16  
**Status**: Pronto para Execução  
**Próxima revisão**: Semana 2 (MVP checkpoint)
