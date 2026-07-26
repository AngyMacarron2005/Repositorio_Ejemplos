# Comandos Kubernetes

## Información

Versión

```bash
kubectl version
```

Información del clúster

```bash
kubectl cluster-info
```

Ver nodos

```bash
kubectl get nodes
```

---

## Pods

Listar Pods

```bash
kubectl get pods
```

Información detallada

```bash
kubectl describe pod nombre
```

Logs

```bash
kubectl logs nombre
```

Entrar al Pod

```bash
kubectl exec -it nombre -- bash
```

Eliminar

```bash
kubectl delete pod nombre
```

---

## Deployments

Ver

```bash
kubectl get deployments
```

Crear

```bash
kubectl apply -f deployment.yaml
```

Eliminar

```bash
kubectl delete deployment nombre
```

Escalar

```bash
kubectl scale deployment nombre --replicas=5
```

Reiniciar

```bash
kubectl rollout restart deployment nombre
```

Historial

```bash
kubectl rollout history deployment nombre
```

Estado

```bash
kubectl rollout status deployment nombre
```

---

## Services

Ver

```bash
kubectl get svc
```

Eliminar

```bash
kubectl delete svc nombre
```

---

## Namespaces

Ver

```bash
kubectl get namespaces
```

Crear

```bash
kubectl create namespace pruebas
```

Cambiar namespace

```bash
kubectl config set-context --current --namespace=pruebas
```

---

## ConfigMap

Ver

```bash
kubectl get configmaps
```

Eliminar

```bash
kubectl delete configmap nombre
```

---

## Secret

Ver

```bash
kubectl get secrets
```

Eliminar

```bash
kubectl delete secret nombre
```

---

## Ingress

Ver

```bash
kubectl get ingress
```

---

## Almacenamiento

Persistent Volumes

```bash
kubectl get pv
```

Persistent Volume Claims

```bash
kubectl get pvc
```

---

## Recursos

Ver uso CPU/RAM

```bash
kubectl top pods
```

```bash
kubectl top nodes
```

---

## Aplicar YAML

Aplicar uno

```bash
kubectl apply -f archivo.yaml
```

Aplicar carpeta

```bash
kubectl apply -f .
```

Eliminar recursos

```bash
kubectl delete -f .
```

---

## Eventos

```bash
kubectl get events
```

---

## Todos los recursos

```bash
kubectl get all
```

---

## Ayuda

```bash
kubectl explain deployment
```

```bash
kubectl explain service
```

```bash
kubectl explain pod
```

```bash
kubectl explain ingress
```