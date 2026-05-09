# 🎓 Sistema de Reconocimiento Facial con OpenCV

> Proyecto Integrador — Programación I y II  
> Licenciatura en Inteligencia Artificial · Instituto Politécnico de Leiria (IPL)

---

## 📌 Descripción

Este proyecto implementa un sistema completo de **reconocimiento facial** en Python utilizando OpenCV. El flujo está dividido en tres etapas independientes:

1. **Captura** de imágenes de rostros desde la cámara web.
2. **Entrenamiento** de un modelo LBPH con las imágenes capturadas.
3. **Reconocimiento** en tiempo real comparando nuevos fotogramas contra el modelo.

---

## 📂 Estructura del repositorio

```
reconocimiento-facial/
├── captura.py            # Script 1 — Captura de rostros
├── entrenamiento.py      # Script 2 — Entrenamiento del modelo LBPH
├── reconocimiento.py     # Script 3 — Reconocimiento en tiempo real
├── data/                 # Imágenes capturadas (generadas en ejecución, no se suben)
├── trainer/              # Modelo entrenado trainer.yml (generado en ejecución, no se sube)
├── cascades/             # Clasificador Haar XML (descarga manual — ver instrucciones)
├── requirements.txt      # Dependencias del proyecto
├── .gitignore            # Archivos y carpetas excluidos del repositorio
└── README.md             # Este archivo
```

---

## ⚙️ Requisitos

- Python **3.8** o superior
- Cámara web funcional

### Instalación de dependencias

```bash
pip install -r requirements.txt
```

O de forma manual:

```bash
pip install opencv-contrib-python numpy Pillow
```

### Clasificador Haar

Descarga el archivo `haarcascade_frontalface_default.xml` desde el repositorio oficial de OpenCV y colócalo en la carpeta `cascades/`:

```
https://github.com/opencv/opencv/tree/master/data/haarcascades
```

---

## 🚀 Uso

Ejecuta los scripts **en este orden**:

### Paso 1 — Captura de rostros

```bash
python captura.py
```

- Ingresa un **ID numérico** cuando se te solicite (ej. `1`, `2`, `3`…).
- El script captura hasta **50 imágenes** del rostro detectado.
- Las imágenes se guardan en `data/` con el patrón `User.<ID>.<n>.jpg`.
- Presiona `q` para salir antes de las 50 capturas.
- Para registrar **múltiples usuarios**, repite este paso con un ID diferente por persona.

### Paso 2 — Entrenamiento del modelo

```bash
python entrenamiento.py
```

- Procesa todas las imágenes en `data/`.
- Entrena el modelo LBPH y guarda `trainer/trainer.yml`.

### Paso 3 — Reconocimiento en tiempo real

```bash
python reconocimiento.py
```

- Abre la cámara y detecta rostros en cada fotograma.
- Muestra el **ID reconocido** (verde) o "Desconocido" (rojo) según el umbral de confianza.
- Presiona `q` para salir.

---

## 🔧 Configuración

En `reconocimiento.py` puedes ajustar el umbral de confianza:

```python
UMBRAL_CONFIANZA = 50  # Valores más bajos = más estricto
```

| Valor | Comportamiento |
|-------|----------------|
| < 30  | Muy estricto — puede no reconocer al usuario |
| 40–60 | Equilibrado — recomendado para interiores bien iluminados |
| > 70  | Permisivo — mayor riesgo de falsos positivos |

---

## 📚 Tecnologías utilizadas

| Biblioteca | Uso |
|------------|-----|
| `opencv-contrib-python` | Captura de vídeo, detección Haar, reconocedor LBPH |
| `numpy` | Manipulación de arrays de imagen |
| `Pillow` | Lectura y conversión de imágenes en el entrenamiento |

---

## 📄 Licencia

Proyecto académico de uso educativo. Sin licencia comercial.
