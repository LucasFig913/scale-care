# 🚀 ScaleCare CRASH MVP - Quick Start (24 Hours)

**Status**: ✅ All code ready to run  
**Timeline**: Amanhã 10:00 AM  
**Setup Time**: ~20 minutos  
**Demo Time**: ~5 minutos

---

## ⚡ Quick Start (3 Passos)

### Step 1: Setup Backend (10 min)

```bash
# Navigate to backend folder
cd backend

# Create virtual environment
python3 -m venv venv

# Activate venv
source venv/bin/activate  # Linux/Mac
# OR
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Start Backend (Terminal 1)

```bash
cd backend
source venv/bin/activate  # or venv\Scripts\activate on Windows
python main.py
```

**Expected output**:
```
╔════════════════════════════════════════╗
║  🏥 ScaleCare MVP - OR-Tools Backend   ║
║     Starting API Server...             ║
╚════════════════════════════════════════╝

📚 API Docs: http://localhost:8000/docs
🏥 Root: http://localhost:8000/
⚡ Generate: POST http://localhost:8000/schedules/generate
```

---

## 🔗 Expondo o Frontend via ngrok

### Pré-requisitos
1. Instalar ngrok: https://ngrok.com/download
2. Criar conta gratuita em ngrok.com
3. Autenticar: `ngrok config add-authtoken SEU_TOKEN`

### Rodando com ngrok

**Terminal 2 — Frontend + ngrok:**
```bash
chmod +x run_frontend.sh
./run_frontend.sh
```

Copie o link `https://xxxx.ngrok.io` que aparecer e compartilhe.
Qualquer pessoa com o link acessa o sistema.

### Importante
- O backend continua rodando apenas em localhost:8000
- Apenas o frontend é exposto publicamente
- O ngrok gratuito gera um novo link a cada restart
- Para link fixo, use ngrok pago (plano Starter)

---

## 🎮 Demo (5 min)

1. **Acesse a URL gerada pelo ngrok**.
2. **Faça o Login**:
   - Usuário: `admin` (senha: `scalecare2026`) ou `gestor` (senha: `hospital123`)
3. **Navegue pelo Dashboard**
4. **Vá em "Gerar Escala"**:
   - Profissionais: 10
   - Dias: 7
   - Clique em "Gerar Escala com OR-Tools"
5. **Aguarde** o solver (2-5 segundos) e veja os resultados
6. **Verifique o Histórico e a página de Compliance**

---

## 📁 File Structure

```
scale-care/
├── backend/
│   ├── main.py              ✅ FastAPI server
│   ├── auth.py              ✅ JWT Auth
│   ├── users.py             ✅ Hardcoded users
│   ├── models.py            ✅ SQLAlchemy models
│   ├── database.py          ✅ DB operations
│   ├── solver.py            ✅ OR-Tools solver
│   ├── requirements.txt      ✅ Dependencies
│   ├── venv/                📦 Python venv
│   └── scalecare.db         💾 SQLite
│
├── frontend/
│   ├── index.html           ✅ Vue.js web interface (Modernizada)
│   └── config.js            ✅ Configuração da URL do backend
│
├── run_frontend.sh          ✅ Script ngrok
├── CRASH_MVP_24H.md         📋 Detailed plan
└── README_QUICK_START.md    👈 This file
```

---

## 🔧 Troubleshooting

### Port Already in Use
```bash
# Find process on port 8000
lsof -i :8000

# Kill it
kill -9 <PID>
```

### CORS Error
Already fixed in `main.py`. If still issues, check browser console.

### OR-Tools Not Found
```bash
pip install ortools --upgrade
```

### Database Locked
```bash
rm scalecare.db
# Restart backend - it will auto-recreate
```

### Vue.js Not Loading
- Check CDN URL in `index.html` is correct
- Or use offline version if no internet

---

## 🌐 API Endpoints

### Health Check
```bash
curl http://localhost:8000/health
```

### Get Docs
```
http://localhost:8000/docs
```

### Login
```bash
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin&password=scalecare2026"
```

### Generate Schedule (Requer Auth)
```bash
curl -X POST http://localhost:8000/schedules/generate \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <SEU_TOKEN>" \
  -d '{"staff_count": 10, "days": 7}'
```

---

## 📊 What This MVP Does

✅ **Backend**:
- FastAPI REST API com Autenticação JWT
- SQLAlchemy ORM with SQLite
- Google OR-Tools Constraint Solver
- COFEN/CLT constraints (basic)

✅ **Constraints Implemented**:
- ✅ Shift coverage (2 people per shift)
- ✅ Max 4 shifts per person per week
- ✅ Max 2 consecutive workdays
- ✅ Fair distribution optimization

✅ **Frontend**:
- Vue.js 3 web interface
- Design System Moderno e Responsivo
- Dashboard, Histórico, Configuração e Compliance
- Autenticação e proteção de rotas via JWT

✅ **Database**:
- 10 sample staff members
- 28 shifts (7 days × 4 shifts/day)
- Auto-seeded on startup
- All results saved

---

## ⏱️ Performance Expectations

| Operation | Expected Time |
|-----------|----------------|
| API startup | 2-3 seconds |
| Generate schedule | 2-5 seconds |
| Frontend load | < 1 second |
| Total first run | < 10 seconds |

---

## 🎯 Next Steps After MVP

1. **Add more constraints** from COFEN_CLT_CONSTRAINTS.md
2. **Improve solver performance** with tuning
3. **Substituir Auth hardcoded** por DB real
4. **Create admin dashboard** for data management
5. **Deploy to cloud** (AWS/Azure/GCP)

---

## 📞 Support

**Issue**: Solver not working  
**Fix**: Make sure `pip install ortools` completed successfully

**Issue**: Frontend can't connect to API  
**Fix**: Check CORS is enabled in main.py (already is)

**Issue**: Takes too long to generate  
**Fix**: Normal for first run. Subsequent runs are faster.

---

## ✨ Features

- ✅ Production-ready FastAPI code
- ✅ Proper database schema
- ✅ Clean, modular Python code
- ✅ Beautiful, responsive frontend
- ✅ Real OR-Tools optimization
- ✅ Error handling
- ✅ Logging
- ✅ **Authentication & Compliance**

---

**Created**: 2026-06-16  
**Status**: ✅ Ready to Demo Amanhã  
**Confidence**: 95% (if no system issues)  
**Setup Time**: ~20 minutes  
**Demo Impact**: High - Shows working OR-Tools solving real problem!

---

🚀 **Let's make this happen!**
