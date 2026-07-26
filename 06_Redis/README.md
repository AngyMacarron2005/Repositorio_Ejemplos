# Redis

Redis es una base de datos NoSQL que almacena la información en memoria RAM.

---

## ¿Para qué sirve?

- Caché
- Sesiones
- Colas
- Contadores
- Mensajería
- Datos temporales

---

## Arquitectura

Cliente

↓

Aplicación

↓

Redis

↓

Respuesta

---

## Instalar con Docker

```bash
docker run --name redis-server -p 6379:6379 redis
```

---

## Verificar

```bash
docker ps
```

---

## Acceder al contenedor

```bash
docker exec -it redis-server redis-cli
```

---

## Comandos básicos

Guardar

```bash
SET usuario Angy
```

Consultar

```bash
GET usuario
```

Eliminar

```bash
DEL usuario
```

Incrementar

```bash
INCR contador
```

Ver todas las claves

```bash
KEYS *
```

Vaciar la base

```bash
FLUSHALL
```

Salir

```bash
EXIT
```

---

## TTL

Guardar un dato temporal

```bash
SET token abc123 EX 60
```

Caduca en 60 segundos.

Consultar tiempo restante

```bash
TTL token
```

---

## Casos de uso

- Login
- Tokens JWT
- Caché
- Rankings
- Carritos de compra
- Sistemas distribuidos
- Microservicios

---

## Ventajas

- Muy rápido
- Millones de operaciones por segundo
- Fácil integración
- Muy ligero
- Ideal para caché

---

## Desventajas

- Los datos están principalmente en memoria
- No sustituye una base de datos relacional

# Comandos Redis para memorizar:
docker run --name redis-server -p 6379:6379 redis

docker ps

docker exec -it redis-server redis-cli

SET nombre Angy

GET nombre

DEL nombre

KEYS *

FLUSHALL

INCR contador

TTL nombre

EXIT