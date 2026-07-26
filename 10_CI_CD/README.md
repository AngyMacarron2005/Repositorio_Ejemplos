# CI/CD

CI/CD significa:

CI → Continuous Integration

CD → Continuous Delivery / Continuous Deployment

---

## ¿Qué hace?

Automatiza el proceso de desarrollo.

En lugar de ejecutar manualmente:

- pruebas
- compilación
- despliegue

GitHub lo hace automáticamente.

---

## Flujo

Desarrollador

↓

Git Push

↓

GitHub

↓

GitHub Actions

↓

Tests

↓

Build

↓

Deploy

---

## Componentes

Workflow

↓

Jobs

↓

Steps

↓

Actions

---

## Workflow

Archivo YAML que contiene todo el Pipeline.

---

## Job

Grupo de tareas.

Ejemplo

Build

Test

Deploy

---

## Step

Paso individual.

Ejemplo

Instalar Python.

---

## Action

Acción creada por GitHub o la comunidad.

Ejemplo

actions/checkout

actions/setup-python

---

## Ubicación

```

.github/workflows/github-actions.yml

```

---

## Ejemplo

```bash
git add .

git commit -m "Nuevo cambio"

git push origin main
```

↓

GitHub Actions inicia automáticamente.

---

## Ventajas

- Automatización
- Calidad del código
- Integración continua
- Menos errores
- Despliegues rápidos

---

## Conceptos importantes

CI

Integración continua.

CD

Entrega continua.

Pipeline

Conjunto de procesos automatizados.

Workflow

Archivo YAML.

Job

Grupo de tareas.

Step

Acción individual.

Action

Acción reutilizable.

Runner

Máquina virtual donde se ejecuta el Workflow.

# Comandos Importantes:
git add .

git commit -m "Mensaje"

git push origin main