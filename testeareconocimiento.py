import cv2
import os
import numpy as np

#Solo para pruebas

# Rutas
DATA_PATH = r'C:\Users\Usuario\Desktop\Reconocimiento Facial\Data'
MODEL_PATH = r'C:\Users\Usuario\Desktop\Reconocimiento Facial\modeloFisherFace.xml'

# Cargar el modelo entrenado
recognizer = cv2.face.FisherFaceRecognizer_create()
recognizer.read(MODEL_PATH)

# Clasificador Haarcascade
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# Cargar nombres de usuarios
people_list = sorted(os.listdir(DATA_PATH))
label_to_user = {i: name for i, name in enumerate(people_list)}

print("Modelo cargado correctamente.")
print(" Usuarios registrados:", label_to_user)

# Abrir la cámara
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("No se pudo acceder a la cámara.")
    exit()

print(" Presioná 'ESC' para salir.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        rostro = gray[y:y+h, x:x+w]
        rostro = cv2.resize(rostro, (150, 150))

        label, confidence = recognizer.predict(rostro)

        # UMBRAL A
        UMBRAL = 480  
        if confidence < UMBRAL:
            nombre = label_to_user.get(label, "Desconocido")
            color = (0, 255, 0)
            texto = f"{nombre} ({confidence:.2f})"
        else:
            nombre = "Desconocido"
            color = (0, 0, 255)
            texto = f"{nombre} ({confidence:.2f})"

        # Dibujar rectángulo y texto
        cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)
        cv2.putText(frame, texto, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

    cv2.imshow("Reconocimiento Facial - Test", frame)

    # Presionar ESC para salir
    tecla = cv2.waitKey(1)
    if tecla == 27:
        break

cap.release()
cv2.destroyAllWindows()
print("Prueba finalizada correctamente.")
