# Grafana

Grafana permite visualizar las métricas recopiladas por Prometheus mediante dashboards interactivos.

---

## Arquitectura

Aplicación

↓

Prometheus

↓

Grafana

↓

Dashboard

↓

Usuario

---

## Ejecutar con Docker

```bash
docker run -d \
-p 3000:3000 \
grafana/grafana
```

---

## Acceder

```
http://localhost:3000
```

Usuario

```
admin
```

Contraseña

```
admin
```

---

## Flujo

FastAPI

↓

Prometheus

↓

Grafana

↓

Dashboard

---

## ¿Qué puede mostrar?

- CPU
- RAM
- Tráfico
- Peticiones
- Tiempo de respuesta
- Usuarios activos
- Errores
- Base de datos

---

## Crear un Dashboard

1. Iniciar sesión.
2. Agregar Data Source.
3. Seleccionar Prometheus.
4. Crear Dashboard.
5. Agregar Panel.
6. Escribir consulta PromQL.
7. Guardar.

---

## Ejemplos de consultas

Estado

```text
up
```

CPU

```text
process_cpu_seconds_total
```

Memoria

```text
process_resident_memory_bytes
```

Peticiones

```text
http_requests_total
```

---

## Ventajas

- Interfaz gráfica
- Muy personalizable
- Integración con múltiples fuentes de datos
- Alertas
- Dashboards en tiempo real

# Comandos Importantes:
docker run -d -p 3000:3000 grafana/grafana