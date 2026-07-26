from fastapi import FastAPI

app = FastAPI(
    title="Ejemplo FastAPI",
    description="API de ejemplo para estudiar",
    version="1.0"
)

@app.get("/")
def inicio():
    return {
        "mensaje": "¡FastAPI funcionando!"
    }

@app.get("/saludo/{nombre}")
def saludo(nombre: str):
    return {
        "mensaje": f"Hola {nombre}"
    }

@app.get("/health")
def health():
    return {
        "status": "OK"
    }