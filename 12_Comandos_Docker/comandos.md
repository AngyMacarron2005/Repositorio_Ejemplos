# Comandos Docker

## Información

Versión

```bash
docker --version
```

Información general

```bash
docker info
```

---

## Imágenes

Listar imágenes

```bash
docker images
```

Descargar imagen

```bash
docker pull nginx
```

Eliminar imagen

```bash
docker rmi nginx
```

Construir imagen

```bash
docker build -t mi_app .
```

---

## Contenedores

Crear contenedor

```bash
docker run nginx
```

Crear con puerto

```bash
docker run -p 8080:80 nginx
```

Modo segundo plano

```bash
docker run -d nginx
```

Nombrar contenedor

```bash
docker run --name servidor nginx
```

Listar contenedores activos

```bash
docker ps
```

Listar todos

```bash
docker ps -a
```

Detener

```bash
docker stop nombre
```

Iniciar

```bash
docker start nombre
```

Reiniciar

```bash
docker restart nombre
```

Eliminar

```bash
docker rm nombre
```

---

## Logs

Ver logs

```bash
docker logs nombre
```

Seguir logs

```bash
docker logs -f nombre
```

---

## Entrar al contenedor

```bash
docker exec -it nombre bash
```

---

## Redes

Ver redes

```bash
docker network ls
```

Crear red

```bash
docker network create mi_red
```

Eliminar red

```bash
docker network rm mi_red
```

---

## Volúmenes

Ver

```bash
docker volume ls
```

Crear

```bash
docker volume create datos
```

Eliminar

```bash
docker volume rm datos
```

---

## Docker Compose

Levantar servicios

```bash
docker compose up
```

Segundo plano

```bash
docker compose up -d
```

Reconstruir

```bash
docker compose up --build
```

Detener

```bash
docker compose down
```

Ver logs

```bash
docker compose logs
```

---

## Limpieza

Eliminar contenedores detenidos

```bash
docker container prune
```

Eliminar imágenes no utilizadas

```bash
docker image prune
```

Eliminar todo

```bash
docker system prune -a
```