# Docker Compose

Docker Compose permite ejecutar varios contenedores mediante un único archivo YAML.

---

## Arquitectura

```
Cliente

↓

Nginx

↓

API

↓

Base de datos
```

---

## Servicios

- Nginx
- API Python

---

## Iniciar

```bash
docker compose up
```

---

## Iniciar en segundo plano

```bash
docker compose up -d
```

---

## Detener

```bash
docker compose down
```

---

## Reconstruir

```bash
docker compose up --build
```

---

## Ver contenedores

```bash
docker ps
```

---

## Ver logs

```bash
docker compose logs
```

---

## Ver logs de un servicio

```bash
docker compose logs api
```

---

## Reiniciar un servicio

```bash
docker compose restart api
```

---

## Eliminar contenedores y redes

```bash
docker compose down --volumes
```

---

## Conceptos importantes

### Service

Representa un contenedor administrado por Docker Compose.

### Volume

Permite compartir archivos entre el host y el contenedor.

### Port

Relaciona un puerto del equipo con uno del contenedor.

Ejemplo:

```
8000:8000

PC → Contenedor
```

### Restart

Define la política de reinicio del contenedor.

- no
- always
- unless-stopped
- on-failure

---

## Ventajas

- Ejecuta múltiples contenedores.
- Configuración centralizada.
- Redes automáticas.
- Fácil escalabilidad.
- Ideal para desarrollo local.