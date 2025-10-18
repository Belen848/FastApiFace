from fastapi import Depends, Form
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from models import TokenResponse, UserInfo
from service import AuthService


bearer_scheme = HTTPBearer()

class AuthController:
  
    #controlar logica de autenticacion
    

    @staticmethod
    def read_root():
        
        #Endpoint raíz con información básica y enlace a la documentación
        
        return {
            "message": (
                "Bienvenido al sistema de autenticación Keycloak. "
                "Usa el endpoint /login para autenticarte y /protected para acceder a recursos protegidos."
            ),
            "documentation": "/docs",
        }

    @staticmethod
    def login(username: str = Form(...), password: str = Form(...)) -> TokenResponse:
        
        #Autentica y devuelve el token
        
        access_token = AuthService.authenticate_user(username, password)

        if not access_token:
            raise HTTPException(
                status_code=401,
                detail="Nombre de usuario o contraseña inválidos",
            )

        return TokenResponse(access_token=access_token)

    @staticmethod
    def protected_endpoint(
        credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
    ) -> UserInfo:
        
        #Accede a un recurso protegido que requiere token válido.
        
        token = credentials.credentials
        user_info = AuthService.verify_token(token)

        if not user_info:
            raise HTTPException(
                status_code=401,
                detail="token invalido",
                headers={"WWW-Authenticate": "Bearer"},
            )

        return user_info
