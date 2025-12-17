# 📧 Detector de Spam

**Práctica de Detector de Spam**  
**Autor:** Angel de Jesús Torres Jiménez  
**Curso:** Fundamentos de Programación - AIA14B2  
**Fecha:** Diciembre 2025

---

## 📋 ¿Qué es y que hace la práctica? / ¿Qué aprendimos?

Este proyecto es un **detector de spam** que utiliza técnicas de **Machine Learning** para clasificar automáticamente mensajes de texto como SPAM o NO SPAM. 

### ¿Qué hace?
El programa:
- **Carga** un dataset de mensajes etiquetados (spam.csv)
- **Entrena** un modelo de clasificación usando el algoritmo Naive Bayes
- **Evalúa** la precisión del modelo con datos de prueba
- **Predice** si nuevos mensajes son spam o no

### ¿Qué aprendimos?
Durante esta práctica aprendimos:
- 📊 **Procesamiento de datos** con pandas para cargar y manipular datasets
- 🤖 **Machine Learning básico** con scikit-learn
- 📝 **Vectorización de texto** usando CountVectorizer para convertir texto en números
- 🎯 **Clasificación supervisada** con el algoritmo Multinomial Naive Bayes
- ✅ **Evaluación de modelos** calculando la precisión (accuracy)
- 🔧 **Estructura de proyectos** organizando código, datos y documentación
- 🐍 **Buenas prácticas en Python** con manejo de rutas y funciones

---

## 🛠️ ¿Cómo lo hicimos? / Tecnologías-Librerías utilizadas

### Tecnologías principales:
- **Python 3.7+**: Lenguaje de programación principal
- **Git/GitHub**: Control de versiones y repositorio remoto

### Librerías utilizadas:

| Librería | Versión | Uso |
|----------|---------|-----|
| **pandas** | 2.3.3 | Manipulación y análisis de datos (cargar CSV, filtrar columnas) |
| **scikit-learn** | 1.7.2 | Framework de Machine Learning (modelo, vectorización, métricas) |
| **numpy** | 2.3.4 | Operaciones numéricas y arrays (dependencia de scikit-learn) |
| **joblib** | 1.5.2 | Serialización eficiente (para guardar/cargar modelos) |
| **scipy** | 1.16.3 | Computación científica (dependencia de scikit-learn) |

### Componentes de scikit-learn utilizados:
- `CountVectorizer`: Convierte texto en matriz de frecuencias de palabras
- `MultinomialNB`: Clasificador Naive Bayes para datos discretos (conteos de palabras)
- `train_test_split`: Divide datos en conjuntos de entrenamiento y prueba
- `accuracy_score`: Calcula la precisión del modelo

### Estructura del proyecto:
```
spam-detector/
│
├── data/
│   └── spam.csv          # Dataset con mensajes etiquetados
│
├── src/
│   └── spam_detector.py  # Código principal del detector
│
├── requirements.txt      # Dependencias del proyecto
├── README.md            # Documentación (este archivo)
└── LICENSE              # Licencia del proyecto
```

---

## 💼 Trabajo futuro / Oportunidades de mejora / Solución de sus posibles errores

### 🚀 Mejoras técnicas:

1. **Preprocesamiento avanzado de texto**
   - Implementar limpieza de texto (remover puntuación, números)
   - Convertir todo a minúsculas de forma consistente
   - Aplicar stemming o lemmatización para reducir palabras a su raíz
   - Eliminar stopwords (palabras comunes sin valor: "el", "la", "de")

2. **Modelos más avanzados**
   - Probar **SVM (Support Vector Machine)** para mayor precisión
   - Implementar **Random Forest** para clasificación más robusta
   - Explorar **Deep Learning** con redes LSTM o BERT para contexto semántico
   - Comparar múltiples modelos y elegir el mejor

3. **Mejores técnicas de vectorización**
   - Usar **TF-IDF** en lugar de CountVectorizer (considera importancia de palabras)
   - Implementar **n-grams** (bigramas, trigramas) para capturar contexto
   - Probar **word embeddings** (Word2Vec, GloVe) para representaciones semánticas

4. **Evaluación más completa**
   - Implementar **validación cruzada** (k-fold) para resultados más confiables
   - Calcular métricas adicionales: Precision, Recall, F1-Score
   - Generar **matriz de confusión** para analizar errores
   - Crear curvas ROC y calcular AUC

5. **Persistencia del modelo**
   - Guardar modelo entrenado con `joblib.dump()`
   - Cargar modelo guardado para predicciones sin reentrenar
   - Versionar modelos para comparar mejoras

### 🎨 Mejoras de usabilidad:

6. **Interfaz de usuario**
   - Crear **aplicación web** con Flask o Streamlit
   - Permitir que usuarios ingresen mensajes en tiempo real
   - Mostrar probabilidades de spam/no spam
   - Agregar visualizaciones (palabras más comunes en spam)

7. **API REST**
   - Desarrollar endpoints para predicciones remotas
   - Documentar API con Swagger
   - Implementar autenticación y rate limiting

### 📊 Mejoras de datos:

8. **Dataset más robusto**
   - Combinar múltiples fuentes de datos de spam
   - Balancear clases (igual cantidad de spam y no spam)
   - Aumentar tamaño del dataset para mejor generalización
   - Incluir mensajes en español (actualmente son en inglés)

### 🐛 Solución de posibles errores:

**Error 1: `FileNotFoundError` al cargar spam.csv**
- **Causa**: Ruta incorrecta o archivo no existe
- **Solución**: Verificar que `data/spam.csv` existe o ajustar la ruta en línea 9

**Error 2: `UnicodeDecodeError` al leer CSV**
- **Causa**: Encoding incorrecto del archivo
- **Solución**: Ya se maneja con `encoding='latin-1'` (línea 10)

**Error 3: Baja precisión del modelo (<80%)**
- **Causa**: Datos insuficientes o modelo simple
- **Solución**: Implementar preprocesamiento de texto y probar TF-IDF

**Error 4: `ModuleNotFoundError` al ejecutar**
- **Causa**: Librerías no instaladas
- **Solución**: Ejecutar `pip install -r requirements.txt`

**Error 5: Modelo predice todo como "NO SPAM"**
- **Causa**: Clases desbalanceadas en el dataset
- **Solución**: Balancear clases o ajustar pesos del clasificador

**Error 6: Predicciones inconsistentes**
- **Causa**: `random_state` no fijado
- **Solución**: Ya se usa `random_state=42` para reproducibilidad (línea 16)

### 📈 Roadmap futuro:

**Corto plazo (1-2 semanas):**
- ✅ Implementar preprocesamiento de texto
- ✅ Agregar más métricas de evaluación
- ✅ Crear interfaz básica con Streamlit

**Mediano plazo (1-2 meses):**
- 🔄 Probar múltiples modelos y comparar
- 🔄 Implementar guardado/carga de modelos
- 🔄 Crear API REST con FastAPI

**Largo plazo (3+ meses):**
- 🔜 Implementar modelos de deep learning
- 🔜 Entrenar con datasets multilingües
- 🔜 Desplegar en producción (AWS/Azure/GCP)

---

## 📚 Referencias y recursos

- [Documentación de scikit-learn](https://scikit-learn.org/)
- [Pandas User Guide](https://pandas.pydata.org/docs/user_guide/index.html)
- [Naive Bayes Explained](https://scikit-learn.org/stable/modules/naive_bayes.html)
- [SMS Spam Collection Dataset](https://www.kaggle.com/datasets/uciml/sms-spam-collection-dataset)

---

## 🚀 Cómo ejecutar el proyecto

### Requisitos previos:
- Python 3.7 o superior instalado
- pip (gestor de paquetes de Python)

### Instalación:

1. **Clonar o descargar el repositorio**
```bash
git clone https://github.com/tu-usuario/spam-detector.git
cd spam-detector
```

2. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

### Ejecución:

```bash
python src/spam_detector.py
```

### Salida esperada:
```
Accuracy: 0.98
NO SPAM
```

### Probar con tus propios mensajes:
Edita la línea 40 del archivo `spam_detector.py`:
```python
email_prueba = "Tu mensaje aquí"
```

---

## 📄 Licencia

Este proyecto está bajo la licencia MIT. Ver archivo `LICENSE` para más detalles.

---

## 👤 Autor

**Angel de Jesús Torres Jiménez**  
Ingeniería en Inteligencia Artificial  
Universidad de Colima

---

## 🙏 Agradecimientos

- Al profesor Edgar Roberto Brizuela Barbosa por la guía en el proyecto
- A la comunidad de scikit-learn por la excelente documentación
- Al dataset UCI SMS Spam Collection por los datos de entrenamiento
