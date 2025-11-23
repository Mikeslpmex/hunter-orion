import os
from pathlib import Path
from dotenv import load_dotenv

def verificar_env():
    ruta_env = Path(".env")
    if not ruta_env.exists():
        print("❌ No se encontró el archivo .env en la raíz del proyecto.")
        return False

    load_dotenv(dotenv_path=ruta_env)
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")

    if not token or not chat_id:
        print("⚠️ Las variables TELEGRAM_BOT_TOKEN o TELEGRAM_CHAT_ID están vacías o mal escritas.")
        return False

    if not token.startswith("8511825156:"):
        print(f"⚠️ El token parece no pertenecer al bot esperado. Token actual: {token}")
        return False

    print("✅ .env cargado correctamente.")
    print(f"🔐 Token: {token}")
    print(f"💬 Chat ID: {chat_id}")
    return True

if __name__ == "__main__":
    verificar_env()
