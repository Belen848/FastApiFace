import os
import cv2
import imutils
import numpy as np
from fastapi import APIRouter, Form
from recognition import MODEL_PATH, DATA_PATH, recognizer

router = APIRouter()

@router.post("/register")
def register_user(username: str = Form(...)):
    
    #Registro del usuario. Si ya existe, no hace nada. Si es nuevo, abre la cámara, captura rostros y reentrena el modelo.
    
    person_path = os.path.join(DATA_PATH, username)
    
    if os.path.exists(person_path):
        return {"result": "user already registered"}
    
    os.makedirs(person_path)
    cap = cv2.VideoCapture(0)
    faceClassif = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    count = 0
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        frame = imutils.resize(frame, width=640)
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        auxFrame = frame.copy()
        
        faces = faceClassif.detectMultiScale(gray, 1.3, 5)
        for (x, y, w, h) in faces:
            rostro = auxFrame[y:y+h, x:x+w]
            rostro = cv2.resize(rostro, (150, 150), interpolation=cv2.INTER_CUBIC)
            cv2.imwrite(os.path.join(person_path, f'rostro_{count}.jpg'), rostro)
            count += 1
            
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0,255,0), 2)
        
        cv2.imshow("Capturando Rostros", frame)
        k = cv2.waitKey(1)
        if k == 27 or count >= 30:  # ESC o 30 fotos
            break
    
    cap.release()
    cv2.destroyAllWindows()
    
    # Reentrenar modelo
    facesData, labels = [], []
    people_list = sorted(os.listdir(DATA_PATH))
    label = 0
    for person in people_list:
        person_folder = os.path.join(DATA_PATH, person)
        for file_name in os.listdir(person_folder):
            img = cv2.imread(os.path.join(person_folder, file_name), 0)
            facesData.append(img)
            labels.append(label)
        label += 1
    
    recognizer.train(facesData, np.array(labels))
    recognizer.write(MODEL_PATH)
    
    return {"result": "user registered and model updated"}
