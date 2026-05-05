# 🎵 Music Recommender — Sistema de Recomendación Musical

App desplegada: [https://findmusic-recommender.streamlit.app/](https://findmusic-recommender.streamlit.app/)

---

## 📌 Descripción del proyecto

Sistema de recomendación musical basado en el historial de escuchas de usuarios reales de Last.fm. Dado un usuario, el sistema analiza sus patrones de consumo musical y sugiere artistas que probablemente le gusten pero que aún no ha descubierto.

El proyecto cubre el ciclo completo de un proyecto de ciencia de datos: exploración de datos, limpieza, entrenamiento de modelo, evaluación y despliegue de una aplicación web interactiva.

---

## 📂 Estructura del proyecto

```
music-recommender/
├── data/
│   └── lastfm_clean.csv
├── modelo/
│   ├── als_model.pkl
│   ├── matriz_usuario_artista.pkl
│   └── datos_modelo.pkl
├── notebooks/
│   ├── 01_EDA_lastfm.ipynb
│   └── 02_modelo_als.ipynb
├── app/
│   └── app.py
├── requirements.txt
└── README.md
```

---

## 📊 Dataset

- **Fuente:** Last.fm (dataset personal de escuchas reales)
- **Periodo:** Un mes de historial de escuchas
- **Filas:** ~160,000 reproducciones individuales
- **Columnas:** `Username`, `Artist`, `Track`, `Album`, `Date`
- **Usuarios únicos:** 11
- **Artistas únicos:** 22,822

Cada fila representa una reproducción individual, no un conteo agregado. Esto requirió un paso de agregación previo al entrenamiento del modelo.

---

## 🔍 Exploración de datos (Notebook 01)

El análisis exploratorio incluyó:

- Limpieza de nulos, duplicados y reproducciones inválidas
- Filtrado de usuarios con menos de 5 artistas escuchados y artistas con menos de 10 oyentes
- Análisis de los artistas más escuchados por reproducciones totales y oyentes únicos
- Cálculo de la sparsity de la matriz usuario × artista: **79.37%**
- Análisis de actividad por hora del día y día de la semana
- Heatmap de comportamiento por usuario y hora

La transformación logarítmica `log1p` se analizó para el campo `play_count`, aunque finalmente se optó por conteo simple dado el tamaño del dataset.

---

## 🤖 Modelo (Notebook 02)

### Algoritmo: Implicit ALS

Se utilizó **Alternating Least Squares con feedback implícito** de la librería `implicit`. Este algoritmo es el estándar de la industria para datasets donde no existe una calificación explícita del usuario, sino señales indirectas de preferencia como el número de reproducciones.

El modelo representa a usuarios y artistas como vectores en un espacio matemático, de forma que usuarios con gustos similares y artistas escuchados por perfiles similares quedan cerca entre sí.

### Decisiones técnicas

**¿Por qué ALS y no otro modelo?**
El dataset tiene feedback implícito (reproducciones) en lugar de calificaciones explícitas (estrellas), lo que hace a Implicit ALS la opción más adecuada.

**¿Por qué enfoque item-based?**
Con solo 11 usuarios, el filtrado colaborativo user-based no tiene suficiente base estadística. El enfoque item-based — encontrar artistas similares a los que ya escucha el usuario — funciona bien incluso con pocos usuarios gracias a los 22,822 artistas disponibles.

**¿Por qué no se aplicó peso por recencia?**
El dataset cubre un solo mes de historial. Con 30 días de datos, todos los pesos por recencia quedan entre 0.92 y 1.0 — una diferencia tan pequeña que no aporta valor real al modelo. Se documentó como mejora futura para cuando el dataset tenga más histórico.

**¿Por qué no se hizo train/test split?**
Con 11 usuarios, cualquier split reduciría los datos de entrenamiento a un nivel estadísticamente inválido. La evaluación se realizó de forma cualitativa, que es la práctica correcta para datasets de este tamaño.

### Hiperparámetros finales

| Parámetro | Valor |
|---|---|
| `factors` | 80 |
| `regularization` | 0.1 |
| `iterations` | 5 |
| `random_state` | 42 |

### Evaluación

La evaluación fue **cualitativa**: se compararon los artistas recomendados con el historial real de cada usuario, confirmando coherencia de género musical entre ambos. Las métricas cuantitativas como Precision@K o MAP@K no son estadísticamente válidas con 11 usuarios.

Los scores del modelo son bajos en términos absolutos (menores a 0.1) debido al reducido número de usuarios, lo que limita la capacidad del modelo para construir vectores de usuario robustos. Sin embargo, el ordenamiento relativo de las recomendaciones es coherente con los gustos de cada usuario.

---

## 🖥️ App de Streamlit

La aplicación permite a cualquier usuario del dataset:

- Seleccionar su nombre de usuario
- Ver sus 10 artistas más escuchados
- Recibir 10 recomendaciones personalizadas generadas por el modelo

---

## 🛠️ Stack tecnológico

| Herramienta | Uso |
|---|---|
| `pandas` | Manipulación de datos |
| `scipy` | Construcción de matrices sparse |
| `implicit` | Modelo Implicit ALS |
| `matplotlib` / `seaborn` | Visualizaciones en notebooks |
| `streamlit` | App web interactiva |
| `pickle` | Serialización del modelo |

---

## ⚠️ Limitaciones

- **Pocos usuarios:** Con 11 usuarios el modelo tiene capacidad limitada para encontrar patrones de similitud entre perfiles. Los scores absolutos son bajos aunque el ordenamiento sea coherente.
- **Un mes de datos:** El historial corto no permite capturar cambios en los gustos musicales a lo largo del tiempo.
- **Cold start:** El modelo no puede generar recomendaciones para usuarios o artistas nuevos que no estén en el dataset de entrenamiento.
- **Sin metadatos:** No se cuenta con información de género, tempo o características de los artistas, lo que descarta un enfoque content-based.
- **Evaluación solo cualitativa:** La falta de usuarios suficientes impide una evaluación cuantitativa robusta con métricas como Precision@K o MAP@K.

---

## 🚀 Mejoras futuras

- Incorporar más usuarios y un historial de al menos 6-12 meses
- Aplicar peso por recencia (`decay exponencial`) cuando el dataset tenga más histórico
- Implementar evaluación cuantitativa con Precision@K y MAP@K
- Agregar metadatos de artistas (género, popularidad) para un enfoque híbrido
- Resolver el problema de cold start con un modelo de popularidad como fallback
- Mejorar la interfaz de la app con visualizaciones interactivas

---

## 📦 Instalación local

```bash
# Crear entorno con Anaconda
conda create -n music-recommender python=3.11
conda activate music-recommender

# Instalar implicit
conda install -c conda-forge implicit

# Instalar resto de dependencias
pip install streamlit pandas scipy

# Correr la app
streamlit run app/app.py
```

---

## 👤 Autor

Proyecto desarrollado como parte de un portafolio de ciencia de datos.