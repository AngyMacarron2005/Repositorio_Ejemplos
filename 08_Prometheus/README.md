# Prometheus

Prometheus es una herramienta de monitoreo y recolección de métricas.

---

## ¿Qué hace?

Obtiene métricas periódicamente desde aplicaciones y servicios.

---

## Arquitectura

Aplicación

↓

Prometheus

↓

Grafana

↓

Dashboard

---

## Ejecutar con Docker

```bash
docker run -d \
-p 9090:9090 \
-v ./prometheus.yml:/etc/prometheus/prometheus.yml \
prom/prometheus
```

---

## Acceder

```
http://localhost:9090
```

---

## Conceptos

### Job

Grupo de servicios que Prometheus monitorea.

### Target

Aplicación específica.

### Scrape

Proceso mediante el cual Prometheus obtiene métricas.

### Metrics

Información como:

- CPU
- RAM
- Tiempo de respuesta
- Peticiones
- Errores

---

## Consultas (PromQL)

Todas las métricas

```text
up
```

Uso CPU

```text
process_cpu_seconds_total
```

Memoria

```text
process_resident_memory_bytes
```

Número de peticiones

```text
http_requests_total
```

---

## Ventajas

- Muy rápido
- Gratuito
- Fácil integración
- Compatible con Kubernetes
- Compatible con Docker

# Comandos:
docker run -d -p 9090:9090 -v ./prometheus.yml:/etc/prometheus/prometheus.yml prom/prometheus