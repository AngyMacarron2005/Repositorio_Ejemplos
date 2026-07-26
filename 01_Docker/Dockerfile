# Imagen base
FROM python:3.12-slim

# Directorio de trabajo dentro del contenedor
WORKDIR /app

# Copiar requirements
COPY requirements.txt .

# Instalar dependencias
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el resto del proyecto
COPY . .

# Puerto que utilizará FastAPI
EXPOSE 8000

# Comando que ejecutará el contenedor
CMD ["uvicorn","main:app","--host","0.0.0.0","--port","8000"]