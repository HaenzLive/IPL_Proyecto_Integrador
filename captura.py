import cv2
import os

# ── Configuración inicial ─────────────────────────────────────────────────────
face_cascade = cv2.CascadeClassifier(
    'cascades/haarcascade_frontalface_default.xml'
)
os.makedirs('data', exist_ok=True)

# ── Captura de vídeo ──────────────────────────────────────────────────────────
cap = cv2.VideoCapture(0)
user_id = input('Ingrese ID numérico del usuario: ')
count = 0

print(f'Capturando rostro para el usuario {user_id}... Presione q para salir.')

while True:
    ret, frame = cap.read()
    if not ret:
        print('Error al capturar frame')
        break

    frame   = cv2.flip(frame, 1)                        # Efecto espejo
    gris    = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)   # Convertir a grises
    rostros = face_cascade.detectMultiScale(            # Detectar rostros
        gris,
        scaleFactor=1.3,
        minNeighbors=5
    )

    for (x, y, w, h) in rostros:
        count += 1
        # Guardar región del rostro en escala de grises
        cv2.imwrite(f'data/User.{user_id}.{count}.jpg', gris[y:y+h, x:x+w])
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(frame, f'Capturas: {count}/50', (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

    cv2.imshow('Capturando Rostro', frame)

    if cv2.waitKey(1) & 0xFF == ord('q') or count >= 50:
        break

cap.release()
cv2.destroyAllWindows()
print(f'Captura finalizada. {count} imágenes guardadas en data/.')
