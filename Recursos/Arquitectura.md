# Arquitectura de Docker, Kubernetes y Microservicios

## Arquitectura tradicional

```
Usuario
   │
   ▼
Aplicación
   │
   ▼
Base de Datos
```

Toda la aplicación se encuentra en un solo servidor.

---

## Arquitectura con Docker

```
                Docker Host

┌────────────────────────────────────┐

 Contenedor Frontend

 Contenedor Backend

 Contenedor PostgreSQL

 Contenedor Redis

└────────────────────────────────────┘
```

Cada aplicación vive dentro de un contenedor.

---

## Arquitectura con Docker Compose

```
docker-compose.yml

        │

        ▼

Frontend

Backend

PostgreSQL

Redis

Nginx
```

Todos los contenedores se crean automáticamente.

---

## Arquitectura con Kubernetes

```
                 Usuario

                    │

                    ▼

                Ingress

                    │

                    ▼

                 Service

                    │

                    ▼

              Deployment

                    │

         ┌──────────┴──────────┐

         ▼                     ▼

       Pod 1                Pod 2

         │                     │

      Contenedor          Contenedor
```

Kubernetes administra automáticamente los Pods.

---

## Arquitectura completa

```
                 Cliente

                    │

                    ▼

                  Nginx

                    │

                    ▼

                FastAPI API

              ┌────────────┐

              ▼            ▼

        PostgreSQL      Redis

              │

              ▼

        Prometheus

              │

              ▼

           Grafana
```

---

## Flujo completo

Cliente

↓

Nginx

↓

FastAPI

↓

Redis

↓

PostgreSQL

↓

Respuesta