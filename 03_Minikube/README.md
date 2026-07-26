# Minikube

Minikube permite ejecutar un clúster de Kubernetes de forma local para realizar pruebas y desarrollo.

---

## Arquitectura

```
PC

↓

Docker

↓

Minikube

↓

Kubernetes

↓

Pods
```

---

## Flujo de trabajo

1. Iniciar Minikube.
2. Crear Namespace.
3. Aplicar Deployment.
4. Crear Service.
5. Verificar Pods.
6. Acceder a la aplicación.

---

## Comandos más utilizados

```bash
minikube start
minikube status
minikube stop
minikube delete
minikube dashboard
minikube ip
```

---

## Comandos de Kubernetes

```bash
kubectl get pods
kubectl get svc
kubectl get deployments
kubectl apply -f .
kubectl delete -f .
```

---

## Recomendaciones

- Mantener Docker Desktop iniciado.
- Verificar el estado con `minikube status`.
- Revisar los logs cuando un Pod falle.
- Utilizar `kubectl describe` para identificar errores.