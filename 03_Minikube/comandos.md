# Comandos de Minikube

## Iniciar Minikube

```bash
minikube start
```

Inicia un clúster local de Kubernetes.

---

## Iniciar usando Docker como driver

```bash
minikube start --driver=docker
```

Utiliza Docker para crear el clúster.

---

## Ver el estado

```bash
minikube status
```

Muestra si el clúster está ejecutándose.

---

## Obtener la IP

```bash
minikube ip
```

Devuelve la dirección IP del clúster.

---

## Abrir el Dashboard

```bash
minikube dashboard
```

Abre la interfaz gráfica de Kubernetes.

---

## Detener Minikube

```bash
minikube stop
```

Apaga el clúster sin eliminarlo.

---

## Reiniciar Minikube

```bash
minikube start
```

Vuelve a iniciar el clúster detenido.

---

## Eliminar el clúster

```bash
minikube delete
```

Elimina completamente el clúster.

---

## Ver los nodos

```bash
kubectl get nodes
```

Muestra los nodos del clúster.

---

## Ver los Pods

```bash
kubectl get pods
```

Lista todos los Pods.

---

## Ver todos los recursos

```bash
kubectl get all
```

Muestra Pods, Services, Deployments, etc.

---

## Crear recursos

```bash
kubectl apply -f archivo.yaml
```

Aplica un archivo YAML.

---

## Eliminar recursos

```bash
kubectl delete -f archivo.yaml
```

Elimina el recurso definido en un YAML.

---

## Ver logs

```bash
kubectl logs nombre-del-pod
```

Muestra los registros de un Pod.

---

## Acceder al contenedor

```bash
kubectl exec -it nombre-del-pod -- bash
```

Abre una terminal dentro del contenedor.

---

## Obtener información del Pod

```bash
kubectl describe pod nombre-del-pod
```

Muestra información detallada.

---

## Escalar un Deployment

```bash
kubectl scale deployment nginx-deployment --replicas=5
```

Cambia el número de Pods.

---

## Reiniciar un Deployment

```bash
kubectl rollout restart deployment nginx-deployment
```

Reinicia los Pods del Deployment.

---

## Ver historial del Deployment

```bash
kubectl rollout history deployment nginx-deployment
```

Muestra el historial de despliegues.

---

## Obtener el Service desde Minikube

```bash
minikube service nombre-service
```

Abre automáticamente el Service en el navegador.

---

## Habilitar Ingress

```bash
minikube addons enable ingress
```

Activa el controlador Ingress.

---

## Ver Addons

```bash
minikube addons list
```

Lista los complementos disponibles.

---

## Ver consumo de recursos

```bash
kubectl top pods
```

Uso de CPU y memoria por Pod.

```bash
kubectl top nodes
```

Uso de CPU y memoria por nodo.