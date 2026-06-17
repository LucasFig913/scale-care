#!/bin/bash
# ScaleCare Frontend Runner com ngrok
# Uso: ./run_frontend.sh

FRONTEND_PORT=8001
BACKEND_URL=${BACKEND_URL:-"http://localhost:8000"}

echo "╔══════════════════════════════════════╗"
echo "║  🏥 ScaleCare - Frontend + ngrok      ║"
echo "╚══════════════════════════════════════╝"
echo ""

# Verifica se ngrok está instalado
if ! command -v ngrok &> /dev/null; then
    echo "❌ ngrok não encontrado!"
    echo "   Instale em: https://ngrok.com/download"
    echo "   Ou via homebrew: brew install ngrok"
    exit 1
fi

# Inicia servidor HTTP em background
echo "🌐 Iniciando servidor frontend na porta $FRONTEND_PORT..."
cd frontend && python -m http.server $FRONTEND_PORT > server.log 2>&1 &
HTTP_PID=$!
cd ..

sleep 1

# Inicia ngrok
echo "🔗 Iniciando ngrok..."
echo "   Após iniciar, copie o link https:// para compartilhar"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
ngrok http $FRONTEND_PORT

# Cleanup ao encerrar
kill $HTTP_PID 2>/dev/null
echo ""
echo "✅ Frontend encerrado."
