import cv2

# ── Cargar recursos ───────────────────────────────────────────────────────────
face_cascade = cv2.CascadeClassifier(
    'cascades/haarcascade_frontalface_default.xml'
)
reconocedor = cv2.face.LBPHFaceRecognizer_create()
reconocedor.read('trainer/trainer.yml')

UMBRAL_CONFIANZA = 50   # Ajustar según el entorno y la iluminación

# ── Reconocimiento en tiempo real ─────────────────────────────────────────────
cap = cv2.VideoCapture(0)
print('Reconocimiento activo. Presione q para salir.')

while True:
    ret, frame = cap.read()
    if not ret:
        print('Error al capturar frame')
        break

    gris    = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    rostros = face_cascade.detectMultiScale(gris, scaleFactor=1.3, minNeighbors=5)

    for (x, y, w, h) in rostros:
        id_pred, confianza = reconocedor.predict(gris[y:y+h, x:x+w])

        if confianza < UMBRAL_CONFIANZA:
            etiqueta = f'ID: {id_pred}  ({round(confianza, 1)})'
            color    = (0, 200, 0)    # Verde — reconocido
        else:
            etiqueta = 'Desconocido'
            color    = (0, 0, 200)    # Rojo — no reconocido

        cv2.putText(frame, etiqueta, (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
        cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)

    cv2.imshow('Reconocimiento Facial', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
