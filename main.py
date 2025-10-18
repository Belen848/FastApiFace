from fastapi import FastAPI, Depends, Form
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi import Request

# Importar controladores Keycloak
from controller import AuthController
from mfa_registration import router as mfa_router
from mfa_recognition import router as mfa_recog_router

# Importar módulos de reconocimiento facial
from captura import capturar_rostros
from entrenamiento import entrenar_modelo
from reconocimiento import reconocer
from mfa_recognition import face_login

# Inicializar FastAPI
app = FastAPI(title="FastAPI + Keycloak + MFA Facial")

# Inicializar esquema de seguridad Bearer
bearer_scheme = HTTPBearer()

# Incluir router de registro /register (MFA)
app.include_router(mfa_router)
app.include_router(mfa_recog_router)



# Endpoints de autenticación


@app.get("/")
async def read_root():
    
    return AuthController.read_root()


@app.post("/login")
async def login(username: str = Form(...), password: str = Form(...)):
   
   # Endpoint de login: devuelve token JWT de Keycloak.
    
    return AuthController.login(username, password)


@app.get("/protected")
async def protected_endpoint(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
):
   
    #Endpoint protegido: requiere token válido para acceder.
    
    return AuthController.protected_endpoint(credentials)



# Endpoints de Reconocimiento Facial


@app.post("/captura/{nombre}")
def captura(nombre: str):
    
   # Captura rostros del usuario usando la cámara y los guarda en Data/nombre/
   
    return {"resultado": capturar_rostros(nombre)}


@app.post("/entrenar")
def entrenar():
    
    #Entrena el modelo FisherFace con las imágenes capturadas
    
    return {"resultado": entrenar_modelo()}


@app.post("/reconocer")
async def reconocer_usuario(request: Request):
    
   # Endpoint que redirige al flujo de face-login. Recibe JSON con 'usuario' desde PHP.
    
    return await face_login(request)
