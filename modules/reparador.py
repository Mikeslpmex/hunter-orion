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
