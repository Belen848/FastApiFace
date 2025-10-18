import cv2
import os

DATA_PATH = "C:/Users/Usuario/Desktop/Reconocimiento Facial/Data"
MODEL_PATH = "C:/Users/Usuario/Desktop/Reconocimiento Facial/modeloFisherFace.xml"

def reconocer(video_path=0):  # 0 = webcam
    imagePaths = os.listdir(DATA_PATH)
    face_recognizer = cv2.face.FisherFaceRecognizer_create()
    face_recognizer.read(MODEL_PATH)

    cap = cv2.VideoCapture(video_path)
    faceClassif = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

    while True:
        ret, frame = cap.read()
        if not ret:
            break
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        auxFrame = gray.copy()

        faces = faceClassif.detectMultiScale(gray, 1.3, 5)
        for (x, y, w, h) in faces:
            rostro = auxFrame[y:y+h, x:x+w]
            rostro = cv2.resize(rostro, (150, 150), interpolation=cv2.INTER_CUBIC)
            result = face_recognizer.predict(rostro)

            if result[1] < 800:
                name = imagePaths[result[0]]
                cv2.putText(frame, name, (x, y-25), 2, 1.1, (0, 255, 0), 1, cv2.LINE_AA)
                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
            else:
                cv2.putText(frame, "Desconocido", (x, y-20), 2, 0.8, (0, 0, 255), 1, cv2.LINE_AA)
                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 0, 255), 2)

        cv2.imshow("frame", frame)
        k = cv2.waitKey(1)
        if k == 27:
            break

    cap.release()
    cv2.destroyAllWindows()
    return "Reconocimiento finalizado"

#lo usamos de prueba pero llamamos a mfarecognition para comparar verdaderamente el rostro con el almacenado