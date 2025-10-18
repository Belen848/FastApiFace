import os
import cv2
import numpy as np


MODEL_PATH = r'C:\Users\Usuario\Desktop\Reconocimiento Facial\modeloFisherFace.xml'
DATA_PATH = r'C:\Users\Usuario\Desktop\Reconocimiento Facial\Data'


# Inicializar reconocedor y cargar modelo

recognizer = cv2.face.FisherFaceRecognizer_create()
recognizer.read(MODEL_PATH)


faceClassif = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')


people_list = sorted(os.listdir(DATA_PATH))  # carpetas de usuarios
label_to_user = {str(i): name for i, name in enumerate(people_list)}

# Exportamos imagePaths para usar en MFA
imagePaths = people_list


# Detector de rostros global

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')


# Función de verificación de rostro

def verify_face(username: str, image_bytes: bytes) -> bool:
    
    # Convertir bytes a imagen OpenCV
    nparr = np.frombuffer(image_bytes, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    if img is None:
        return False

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)

    for (x, y, w, h) in faces:
        roi_gray = gray[y:y+h, x:x+w]
        
        roi_gray = cv2.resize(roi_gray, (150, 150), interpolation=cv2.INTER_CUBIC)
        label, confidence = recognizer.predict(roi_gray)
        predicted_user = label_to_user.get(str(label))

        if predicted_user == username:
            return True

    return False
