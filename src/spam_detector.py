"""
Detector de Spam usando Machine Learning
Autor: Angel de Jesús Torres Jiménez
Curso: Fundamentos de Programación - AIA14B2

Este script entrena un modelo de clasificación Naive Bayes para detectar spam
en mensajes de texto utilizando el dataset SMS Spam Collection.
"""

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score
import os

# ============================================================================
# 1. CARGA DE DATOS
# ============================================================================
print("🔄 Cargando dataset...")

# Construir ruta relativa al archivo de datos
data_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'spam.csv')

# Cargar CSV con encoding latin-1 (el dataset original usa este encoding)
data = pd.read_csv(data_path, encoding='latin-1')

# Seleccionar solo las columnas relevantes (v1=etiqueta, v2=texto)
data = data[['v1', 'v2']]
data.columns = ['label', 'text']

print(f"✅ Dataset cargado: {len(data)} mensajes")
print(f"   - Spam: {sum(data['label'] == 'spam')} mensajes")
print(f"   - No Spam: {sum(data['label'] == 'ham')} mensajes\n")

# ============================================================================
# 2. DIVISIÓN DE DATOS (Entrenamiento y Prueba)
# ============================================================================
print("🔄 Dividiendo datos en entrenamiento (80%) y prueba (20%)...")

X_train, X_test, y_train, y_test = train_test_split(
    data['text'],      # Textos de los mensajes
    data['label'],     # Etiquetas (spam/ham)
    test_size=0.2,     # 20% para prueba
    random_state=42    # Semilla para reproducibilidad
)

print(f"✅ Datos divididos:")
print(f"   - Entrenamiento: {len(X_train)} mensajes")
print(f"   - Prueba: {len(X_test)} mensajes\n")

# ============================================================================
# 3. VECTORIZACIÓN (Convertir texto a números)
# ============================================================================
print("🔄 Vectorizando texto (convirtiendo palabras a números)...")

# CountVectorizer crea una matriz donde cada columna es una palabra
# y cada fila es un mensaje, con valores indicando frecuencia de palabras
vectorizer = CountVectorizer()

# fit_transform: aprende vocabulario y transforma textos de entrenamiento
X_train_vec = vectorizer.fit_transform(X_train)

# transform: solo transforma textos de prueba (usa vocabulario ya aprendido)
X_test_vec = vectorizer.transform(X_test)

print(f"✅ Vectorización completada:")
print(f"   - Vocabulario: {len(vectorizer.vocabulary_)} palabras únicas")
print(f"   - Matriz de entrenamiento: {X_train_vec.shape}")
print(f"   - Matriz de prueba: {X_test_vec.shape}\n")

# ============================================================================
# 4. ENTRENAMIENTO DEL MODELO
# ============================================================================
print("🔄 Entrenando modelo Multinomial Naive Bayes...")

# Crear y entrenar el modelo
model = MultinomialNB()
model.fit(X_train_vec, y_train)

print("✅ Modelo entrenado exitosamente!\n")

# ============================================================================
# 5. EVALUACIÓN DEL MODELO
# ============================================================================
print("🔄 Evaluando precisión del modelo...")

# Hacer predicciones en el conjunto de prueba
predictions = model.predict(X_test_vec)

# Calcular precisión (accuracy)
accuracy = accuracy_score(y_test, predictions)
print(f"✅ Precisión del modelo: {accuracy:.2%}\n")

# ============================================================================
# 6. FUNCIÓN DE PREDICCIÓN
# ============================================================================
def predice_spam(texto):
    """
    Predice si un texto es SPAM o NO SPAM
    
    Args:
        texto (str): Mensaje a clasificar
    
    Returns:
        str: "SPAM" o "NO SPAM"
    """
    # Vectorizar el texto de entrada
    vec = vectorizer.transform([texto])
    
    # Hacer predicción
    pred = model.predict(vec)[0]
    
    # Retornar resultado legible
    return "SPAM" if pred == "spam" else "NO SPAM"

# ============================================================================
# 7. PRUEBAS DE EJEMPLO
# ============================================================================
print("=" * 60)
print("PRUEBAS DE PREDICCIÓN")
print("=" * 60)

# Ejemplo 1: Mensaje normal (NO SPAM)
email_prueba_1 = "Hi Mark, are we still on for the meeting tomorrow?"
resultado_1 = predice_spam(email_prueba_1)
print(f"\n📧 Mensaje 1:")
print(f"   Texto: '{email_prueba_1}'")
print(f"   Resultado: {resultado_1}")

# Ejemplo 2: Mensaje spam típico
email_prueba_2 = "Win easy money now!!! Just click this link."
resultado_2 = predice_spam(email_prueba_2)
print(f"\n📧 Mensaje 2:")
print(f"   Texto: '{email_prueba_2}'")
print(f"   Resultado: {resultado_2}")

# Ejemplo 3: Tu propio mensaje (modifica aquí)
email_prueba_3 = "Congratulations! You won a free iPhone. Click here to claim."
resultado_3 = predice_spam(email_prueba_3)
print(f"\n📧 Mensaje 3 (personalizado):")
print(f"   Texto: '{email_prueba_3}'")
print(f"   Resultado: {resultado_3}")

print("\n" + "=" * 60)
print("✅ Programa completado exitosamente!")
print("=" * 60)

