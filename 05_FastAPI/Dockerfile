# Imagen oficial de Python
FROM python:3.12-slim

# Carpeta de trabajo
WORKDIR /app

# Copiar dependencias
COPY requirements.txt .

# Instalar dependencias
RUN pip install --no-cache-dir -r requirements.txt

# Copiar proyecto
COPY . .

# Puerto utilizado
EXPOSE 8000

# Ejecutar FastAPI
CMD ["uvicorn","main:app","--host","0.0.0.0","--port","8000"]