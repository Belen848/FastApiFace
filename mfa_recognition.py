from fastapi import APIRouter, Depends, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import cv2
from recognition import recognizer, DATA_PATH, imagePaths, faceClassif

router = APIRouter()
bearer_scheme = HTTPBearer()

@router.post("/face-login")
async def face_login(request: Request):
    
    #Verifica si el rostro capturado corresponde al usuario enviado desde PHP.
    
    data = await request.json()
    usuario_esperado = data.get("usuario", "").strip().lower()

    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    success = False
    nombre_detectado = None

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = faceClassif.detectMultiScale(gray, 1.3, 5)

        for (x, y, w, h) in faces:
            rostro = gray[y:y+h, x:x+w]
            rostro = cv2.resize(rostro, (150, 150), interpolation=cv2.INTER_CUBIC)
            label, confidence = recognizer.predict(rostro)

            UMBRAL = 480
            if confidence < UMBRAL:
                nombre_detectado = imagePaths[label].lower()
                success = True
                break

        if success:
            break

        if cv2.waitKey(1) == 27:
            break

    cap.release()
    cv2.destroyAllWindows()

    if not success:
        return {"status": "error", "message": "Rostro no reconocido", "coincide": False}

    #  COMPARAR con el usuario esperado
    if nombre_detectado == usuario_esperado:
        return {
            "status": "ok",
            "message": f"Rostro verificado correctamente para {nombre_detectado}",
            "coincide": True
        }
    else:
        return {
            "status": "error",
            "message": f"Rostro detectado pertenece a {nombre_detectado}, no a {usuario_esperado}",
            "coincide": False
        }