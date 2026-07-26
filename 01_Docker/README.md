# Docker

Esta carpeta contiene ejemplos básicos de Docker y Docker Compose utilizando una aplicación FastAPI.

---

## ¿Qué es Docker?

Docker es una plataforma que permite empaquetar una aplicación junto con todas sus dependencias en un contenedor, garantizando que funcionará de la misma forma en cualquier equipo.

---

## Archivos

### Dockerfile

Contiene las instrucciones para construir una imagen.

### docker-compose.yml

Permite ejecutar uno o varios contenedores con una sola orden.

---

## Construir la imagen

```bash
docker build -t mi_api .
```

---

## Ejecutar el contenedor

```bash
docker run -p 8000:8000 mi_api
```

---

## Ejecutar con Docker Compose

```bash
docker compose up
```

---

## Ejecutar en segundo plano

```bash
docker compose up -d
```

---

## Detener

```bash
docker compose down
```

---

## Ver imágenes

```bash
docker images
```

---

## Ver contenedores

```bash
docker ps
```

---

## Ver todos los contenedores

```bash
docker ps -a
```

---

## Eliminar un contenedor

```bash
docker rm nombre_contenedor
```

---

## Eliminar una imagen

```bash
docker rmi nombre_imagen
```

---

## Flujo de trabajo

Código

↓

Dockerfile

↓

docker build

↓

Imagen

↓

docker run

↓

Contenedor

## Comandos Funcionales:
docker build -t nombre .
docker images
docker run -p 8000:8000 nombre
docker ps
docker ps -a
docker stop <id>
docker start <id>
docker restart <id>
docker logs <id>
docker exec -it <id> bash
docker rm <id>
docker rmi nombre
docker compose up
docker compose up -d
docker compose down
docker system prune -a