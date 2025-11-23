#!/bin/bash
# Reparador ceremonial para Hunter-Orion
# Detecta y valida el archivo .env antes de lanzar el bot

PROJECT_DIR="$(dirname "$0")/hunter-orion"
ENV_FILE="$PROJECT_DIR/.env"

echo "🔍 Buscando archivo .env en $PROJECT_DIR..."

if [ ! -f "$ENV_FILE" ]; then
  echo "❌ No se encontró .env en la raíz del proyecto."
  exit 1
fi

# Leer token y chat ID
TOKEN=$(grep TELEGRAM_BOT_TOKEN "$ENV_FILE" | cut -d '=' -f2)
CHAT_ID=$(grep TELEGRAM_CHAT_ID "$ENV_FILE" | cut -d '=' -f2)

if [ -z "$TOKEN" ] || [ -z "$CHAT_ID" ]; then
  echo "⚠️ El archivo .env está incompleto. Debe contener TELEGRAM_BOT_TOKEN y TELEGRAM_CHAT_ID."
  exit 1
fi

echo "✅ Token detectado: $TOKEN"
echo "✅ Chat ID detectado: $CHAT_ID"

# Validar si el token es el nuevo
if [[ "$TOKEN" == *"AAGmn1b6lJ3ipgQTtgsXkzE0TSw_UOW-03g"* ]]; then
  echo "🟢 Token correcto, lanzando bot fundador..."
else
  echo "⚠️ Token viejo detectado, actualizando..."
  sed -i "s/^TELEGRAM_BOT_TOKEN=.*/TELEGRAM_BOT_TOKEN=8511825156:AAGmn1b6lJ3ipgQTtgsXkzE0TSw_UOW-03g/" "$ENV_FILE"
fi

# Lanzar el bot
cd "$PROJECT_DIR"
python hunter-orion.py
