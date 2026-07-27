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


# Ejemplo:
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

productos = []

class Producto(BaseModel):
    nombre: str
    precio: float

@app.get("/")
def inicio():
    return {"mensaje": "API funcionando"}

@app.get("/productos")
def obtener_productos():
    return productos

@app.post("/productos")
def crear_producto(producto: Producto):
    productos.append(producto)
    return {
        "mensaje": "Producto agregado",
        "producto": producto
    }

@app.put("/productos/{indice}")
def actualizar_producto(indice: int, producto: Producto):

    productos[indice] = producto

    return {
        "mensaje":"Producto actualizado",
        "producto":producto
    }

@app.delete("/productos/{indice}")
def eliminar_producto(indice:int):

    eliminado = productos.pop(indice)

    return {
        "mensaje":"Producto eliminado",
        "producto":eliminado
    }
