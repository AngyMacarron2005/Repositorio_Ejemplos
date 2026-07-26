# FastAPI

FastAPI es un framework moderno para construir APIs REST con Python.

---

## Instalación

```bash
pip install fastapi uvicorn
```

---

## Ejecutar

```bash
uvicorn main:app --reload
```

---

## Documentación automática

Swagger

```
http://localhost:8000/docs
```

Redoc

```
http://localhost:8000/redoc
```

---

## Endpoints

GET /

GET /saludo/{nombre}

GET /health

---

## Docker

Construir imagen

```bash
docker build -t fastapi-app .
```

Ejecutar

```bash
docker run -p 8000:8000 fastapi-app
```

---

## Características

- Muy rápido
- Basado en ASGI
- Documentación automática
- Validación de datos
- Compatible con Docker
- Compatible con Kubernetes

---

## Flujo

Cliente

↓

FastAPI

↓

Lógica

↓

Base de datos

↓

Respuesta JSON

# Comandos Utiles:
pip install fastapi

pip install uvicorn

uvicorn main:app --reload

pip freeze > requirements.txt

docker build -t fastapi .

docker run -p 8000:8000 fastapi