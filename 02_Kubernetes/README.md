# Kubernetes

Esta carpeta contiene los recursos básicos utilizados en Kubernetes para desplegar aplicaciones.

---

## Recursos incluidos

- Namespace
- Pod
- Deployment
- Service
- ConfigMap
- Secret
- Ingress
- PersistentVolume
- PersistentVolumeClaim
- HorizontalPodAutoscaler

---

## Flujo de una aplicación

Usuario

↓

Ingress

↓

Service

↓

Deployment

↓

Pods

↓

Contenedor

---

## Aplicar todos los archivos

```bash
kubectl apply -f .
```

---

## Ver Pods

```bash
kubectl get pods -n ejemplo-app
```

---

## Ver Deployments

```bash
kubectl get deployments -n ejemplo-app
```

---

## Ver Services

```bash
kubectl get svc -n ejemplo-app
```

---

## Ver ConfigMaps

```bash
kubectl get configmaps -n ejemplo-app
```

---

## Ver Secrets

```bash
kubectl get secrets -n ejemplo-app
```

---

## Ver Ingress

```bash
kubectl get ingress -n ejemplo-app
```

---

## Ver PVC

```bash
kubectl get pvc -n ejemplo-app
```

---

## Ver PV

```bash
kubectl get pv
```

---

## Ver HPA

```bash
kubectl get hpa -n ejemplo-app
```

---

## Eliminar recursos

```bash
kubectl delete -f .
```

---

## Orden recomendado para crear recursos

1. Namespace
2. ConfigMap
3. Secret
4. PersistentVolume
5. PersistentVolumeClaim
6. Deployment
7. Service
8. Ingress
9. HPA