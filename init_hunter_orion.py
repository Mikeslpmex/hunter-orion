import os, textwrap
from pathlib import Path

def crear_estructura():
    # Directorios principales
    dirs = [
        ".github/workflows", "bin", "src/core", "src/platform",
        "src/utils", "plugins/ideas_bot", "plugins/voice_bot",
        "plugins/image_bot", "plugins/vault_bot", "templates",
        "examples", "build_queue", "apks", "telegram_bot", "modules"
    ]
    for d in dirs:
        Path(d).mkdir(parents=True, exist_ok=True)

    # Archivos raíz
    archivos_raiz = {
        "requirements.txt": "python-telegram-bot\nsupabase\n",
        "requirements-termux.txt": "python-telegram-bot\nsupabase\n",
        ".env.example": textwrap.dedent("""\
            SUPABASE_URL=https://xyzcompany.supabase.co
            SUPABASE_ANON_KEY=tu_api_key
            TELEGRAM_BOT_TOKEN=tu_token
            TELEGRAM_CHAT_ID=tu_chat_id
        """),
        "README.md": "# Hunter-Orion\nProyecto fundador multiplataforma.\n",
        "hunter-orion.py": textwrap.dedent("""\
            from src.core.telegram_bot import run_bot

            if __name__ == '__main__':
                run_bot()
        """),
        "LICENSE": "MIT\n"
    }
    for archivo, contenido in archivos_raiz.items():
        with open(archivo, "w", encoding="utf-8") as f:
            f.write(contenido)

    # Telegram handler
    handlers_py = textwrap.dedent("""\
        from telegram import Update
        from telegram.ext import ContextTypes
        from modules.chat_engine import HunterADSChat

        chat = HunterADSChat()

        async def handlerhunter(update: Update, context: ContextTypes.DEFAULT_TYPE):
            consulta = ' '.join(context.args)
            if not consulta:
                await update.message.reply_text("❌ Debes escribir una consulta. Ejemplo: /hunter crear apk para seguros de vida")
                return

            resultado = chat.generar_respuesta(consulta)
            respuesta = f"🧠 {resultado['respuesta']}\\n\\nSiguientes pasos:\\n" + '\\n'.join([f"{i+1}. {p}" for i, p in enumerate(resultado['siguientes_pasos'])])
            await update.message.reply_text(respuesta)
    """)
    with open("telegram_bot/handlers.py", "w", encoding="utf-8") as f:
        f.write(handlers_py)

    # APK Compiler
    apk_compiler_py = textwrap.dedent("""\
        import os, subprocess
        from pathlib import Path

        class APKCompiler:
            def __init__(self, templatedir="android-template", outputdir="apks"):
                self.templatedir = Path(templatedir)
                self.outputdir = Path(outputdir)
                self.assetsdir = self.templatedir / "app/src/main/assets"
                self.outputdir.mkdir(parents=True, exist_ok=True)

            def procesar_orden(self, order_file: str):
                print(f"📦 Procesando orden: {order_file}")
                basename = Path(order_file).stem
                self.assetsdir.mkdir(parents=True, exist_ok=True)
                configdest = self.assetsdir / "config.json"
                os.replace(order_file, configdest)
                self._compilar()
                unsigned_apk = self.templatedir / "app/build/outputs/apk/release/app-release-unsigned.apk"
                signed_apk = self.outputdir / f"{basename}.apk"
                if unsigned_apk.exists():
                    print("🔐 Firmando APK...")
                    self.firmar(unsigned_apk, signed_apk)
                    print(f"✅ APK generada: {signed_apk}")
                else:
                    print("❌ No se generó APK")

            def _compilar(self):
                subprocess.run(["./gradlew", "assembleRelease"], cwd=self.templatedir, check=True)

            def firmar(self, unsigned_apk: Path, signed_apk: Path):
                keystore = "key.jks"
                with open(keystore, "wb") as f:
                    f.write(bytes(os.environ["SIGNINGKEYBASE64"], "utf-8"))
                subprocess.run([
                    "jarsigner", "-verbose", "-sigalg", "SHA256withRSA", "-digestalg", "SHA-256",
                    "-keystore", keystore,
                    "-storepass", os.environ["SIGNINGKEYPASSWORD"],
                    "-keypass", os.environ["SIGNINGKEYPASSWORD"],
                    str(unsigned_apk),
                    os.environ["SIGNINGKEYALIAS"]
                ], check=True)
                zipalign = self.find_zipalign()
                subprocess.run([zipalign, "-v", "4", str(unsigned_apk), str(signed_apk)], check=True)

            def find_zipalign(self):
                android_home = os.environ.get("ANDROID_HOME")
                for root, dirs, files in os.walk(android_home):
                    if "zipalign" in files:
                        return os.path.join(root, "zipalign")
                raise FileNotFoundError("zipalign no encontrado en ANDROID_HOME")
    """)
    with open("modules/apk_compiler.py", "w", encoding="utf-8") as f:
        f.write(apk_compiler_py)

    # ReparadorPerrón
    reparador_py = textwrap.dedent("""\
        import os, ast, difflib, traceback

        class ReparadorPerrón:
            def __init__(self, ruta_archivo):
                self.ruta = ruta_archivo
                self.codigo_original = ""
                self.codigo_reparado = ""
                self.errores_detectados = []

            def cargar_codigo(self):
                try:
                    with open(self.ruta, "r", encoding="utf-8") as f:
                        self.codigo_original = f.read()
                except Exception as e:
                    print(f"❌ Error al leer el archivo: {e}")
    """)
    with open("modules/reparador.py", "w", encoding="utf-8") as f:
        f.write(reparador_py)

    # Ejemplo JSON
    ejemplo_json = '{ "nombre_app": "miapp", "configuracion": {} }'
    with open("build_queue/miapp.json", "w", encoding="utf-8") as f:
        f.write(ejemplo_json)

    print("✅ Estructura completa y código base generados.")

if __name__ == "__main__":
    crear_estructura()
