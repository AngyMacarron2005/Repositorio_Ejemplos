# PostgreSQL

PostgreSQL es un Sistema de Gestión de Bases de Datos Relacional (RDBMS) de código abierto, ampliamente utilizado en aplicaciones empresariales.

---

## Características

- Base de datos relacional
- Soporta SQL estándar
- Transacciones ACID
- Alta seguridad
- Escalable
- Compatible con Docker y Kubernetes

---

## Arquitectura

Cliente

↓

Aplicación

↓

PostgreSQL

↓

Datos

---

## Ejecutar con Docker

```bash
docker run --name postgres-db \
-e POSTGRES_USER=admin \
-e POSTGRES_PASSWORD=admin123 \
-e POSTGRES_DB=ejemplo \
-p 5432:5432 \
-d postgres
```

---

## Verificar que está ejecutándose

```bash
docker ps
```

---

## Acceder al contenedor

```bash
docker exec -it postgres-db bash
```

---

## Acceder a PostgreSQL

```bash
psql -U admin -d ejemplo
```

---

## Comandos SQL básicos

Crear tabla

```sql
CREATE TABLE usuarios(
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100),
    edad INT
);
```

Insertar

```sql
INSERT INTO usuarios(nombre,edad)
VALUES('Angy',20);
```

Consultar

```sql
SELECT * FROM usuarios;
```

Actualizar

```sql
UPDATE usuarios
SET edad=21
WHERE id=1;
```

Eliminar

```sql
DELETE FROM usuarios
WHERE id=1;
```

Eliminar tabla

```sql
DROP TABLE usuarios;
```

Salir

```sql
\q
```

---

## Puertos

5432 → PostgreSQL

---

## Casos de uso

- Usuarios
- Productos
- Ventas
- Inventario
- Facturación
- CRM

---

## Ventajas

- Muy estable
- Gratuito
- Gran comunidad
- Excelente rendimiento
- Compatible con múltiples lenguajes

# Comandos Importante:
docker run --name postgres-db -e POSTGRES_USER=admin -e POSTGRES_PASSWORD=admin123 -e POSTGRES_DB=ejemplo -p 5432:5432 -d postgres

docker ps

docker exec -it postgres-db bash

psql -U admin -d ejemplo