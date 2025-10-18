import cv2
import os
import numpy as np

DATA_PATH = "C:/Users/Usuario/Desktop/Reconocimiento Facial/Data"
MODEL_PATH = "C:/Users/Usuario/Desktop/Reconocimiento Facial/modeloFisherFace.xml"

def entrenar_modelo():
    peopleList = os.listdir(DATA_PATH)
    labels = []
    facesData = []
    label = 0

    for nameDir in peopleList:
        personPath = os.path.join(DATA_PATH, nameDir)
        for fileName in os.listdir(personPath):
            labels.append(label)
            facesData.append(cv2.imread(os.path.join(personPath, fileName), 0))
        label += 1

    face_recognizer = cv2.face.FisherFaceRecognizer_create()
    print("Entrenando...")
    face_recognizer.train(facesData, np.array(labels))
    face_recognizer.write(MODEL_PATH)
    return f"Modelo entrenado y guardado en {MODEL_PATH}"
