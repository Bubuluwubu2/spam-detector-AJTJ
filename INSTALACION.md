# 🚀 Guía Rápida de Instalación y Uso

## Instalación paso a paso

### 1. Instalar Python
Asegúrate de tener Python 3.7 o superior instalado.
Verifica con:
```bash
python --version
```

### 2. Clonar el repositorio
```bash
git clone https://github.com/tu-usuario/spam-detector.git
cd spam-detector
```

### 3. (Opcional) Crear entorno virtual
Es recomendable usar un entorno virtual:

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 5. Ejecutar el programa
```bash
python src/spam_detector.py
```

## Salida esperada

```
Accuracy: 0.98
NO SPAM
```

## Probar con tus propios mensajes

Edita el archivo `src/spam_detector.py` en la línea 40:

```python
# Cambia este texto por el que quieras probar
email_prueba = "Tu mensaje aquí"
```

### Ejemplos de mensajes SPAM:
- "Win free money now!!! Click here"
- "URGENT: You won $1000000! Claim now"
- "Get rich quick! Amazing opportunity"

### Ejemplos de mensajes NO SPAM:
- "Hi Mark, are we still on for the meeting tomorrow?"
- "Thanks for sending the report. I'll review it tonight."
- "Can you pick up some milk on your way home?"

## Solución de problemas comunes

### Error: "No module named 'pandas'"
**Solución:** Instala las dependencias con `pip install -r requirements.txt`

### Error: "FileNotFoundError: spam.csv"
**Solución:** Verifica que el archivo `data/spam.csv` existe en el proyecto

### Error: "Permission denied"
**Solución:** En Linux/Mac, usa `python3` en lugar de `python`

## Comandos útiles de Git

```bash
# Ver estado de archivos
git status

# Agregar todos los cambios
git add .

# Hacer commit
git commit -m "Tu mensaje personalizado"

# Subir a GitHub
git push origin main
```

## Contacto

Si tienes dudas, contacta a:
**Angel de Jesús Torres Jiménez**
