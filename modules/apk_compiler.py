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
