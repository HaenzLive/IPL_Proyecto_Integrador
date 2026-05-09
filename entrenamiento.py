import cv2
import os
import numpy as np
from PIL import Image

# ── Inicialización ────────────────────────────────────────────────────────────
os.makedirs('trainer', exist_ok=True)
reconocedor = cv2.face.LBPHFaceRecognizer_create()
detector    = cv2.CascadeClassifier(
    'cascades/haarcascade_frontalface_default.xml'
)

# ── Función: cargar imágenes y extraer etiquetas ──────────────────────────────
def get_images_and_labels(path):
    """
    Recorre la carpeta 'path', abre cada imagen .jpg,
    detecta el rostro y extrae el ID del nombre del archivo.
    Retorna dos listas paralelas: rostros (arrays) e ids (enteros).
    """
    image_paths = [
        os.path.join(path, f)
        for f in os.listdir(path)
        if f.endswith('.jpg')
    ]
    rostros = []
    ids     = []

    for ruta_imagen in image_paths:
        # Abrir imagen y convertir a escala de grises
        img_pil   = Image.open(ruta_imagen).convert('L')
        img_numpy = np.array(img_pil, 'uint8')

        # Extraer el ID del nombre del archivo: User.<ID>.<num>.jpg
        id_usuario = int(os.path.split(ruta_imagen)[-1].split('.')[1])

        # Detectar rostros dentro de la imagen guardada
        rostros_detectados = detector.detectMultiScale(img_numpy)
        for (x, y, w, h) in rostros_detectados:
            rostros.append(img_numpy[y:y+h, x:x+w])
            ids.append(id_usuario)

    return rostros, ids

# ── Entrenamiento ─────────────────────────────────────────────────────────────
print('Entrenando el modelo... por favor espere.')
caras, lista_ids = get_images_and_labels('data')

if not caras:
    print('No se encontraron rostros en data/. Ejecute primero captura.py')
else:
    reconocedor.train(caras, np.array(lista_ids))
    reconocedor.save('trainer/trainer.yml')
    print(f'Modelo guardado: trainer/trainer.yml ({len(caras)} muestras).')
