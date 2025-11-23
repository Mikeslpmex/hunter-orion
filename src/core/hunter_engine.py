def safe_call_llm(prompt, fallback="No pude procesar eso ahora. Intenta más tarde."):
    try:
        return "Respuesta simulada a: " + prompt
    except Exception as e:
        return fallback
