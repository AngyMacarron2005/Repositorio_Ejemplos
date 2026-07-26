# Comandos de Git

## Configuración inicial

Ver la versión instalada

```bash
git --version
```

Configurar nombre

```bash
git config --global user.name "Tu Nombre"
```

Configurar correo

```bash
git config --global user.email "correo@ejemplo.com"
```

Ver configuración

```bash
git config --list
```

---

## Crear repositorio

Inicializar un repositorio

```bash
git init
```

Clonar un repositorio

```bash
git clone URL_DEL_REPOSITORIO
```

Ejemplo

```bash
git clone https://github.com/usuario/repositorio.git
```

---

## Estado

Ver estado

```bash
git status
```

Ver historial

```bash
git log
```

Ver historial resumido

```bash
git log --oneline
```

Ver diferencias

```bash
git diff
```

---

## Agregar archivos

Agregar uno

```bash
git add archivo.txt
```

Agregar todos

```bash
git add .
```

---

## Confirmar cambios

Crear commit

```bash
git commit -m "Descripción del cambio"
```

Modificar último commit

```bash
git commit --amend
```

---

## Ramas

Ver ramas

```bash
git branch
```

Crear rama

```bash
git branch desarrollo
```

Cambiar de rama

```bash
git checkout desarrollo
```

O

```bash
git switch desarrollo
```

Crear y cambiar

```bash
git checkout -b nueva-rama
```

Eliminar rama

```bash
git branch -d nombre-rama
```

---

## GitHub

Agregar remoto

```bash
git remote add origin URL
```

Ver remotos

```bash
git remote -v
```

Enviar cambios

```bash
git push origin main
```

Obtener cambios

```bash
git pull origin main
```

Descargar cambios sin mezclar

```bash
git fetch
```

---

## Restaurar

Descartar cambios

```bash
git restore archivo.txt
```

Eliminar del área de preparación

```bash
git restore --staged archivo.txt
```

---

## Etiquetas

Crear tag

```bash
git tag v1.0
```

Enviar tags

```bash
git push origin --tags
```

---

## Stash

Guardar cambios

```bash
git stash
```

Ver stash

```bash
git stash list
```

Recuperar

```bash
git stash pop
```

---

## Ayuda

```bash
git help
```