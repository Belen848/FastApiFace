from fastapi import HTTPException, status
from keycloak.exceptions import KeycloakAuthenticationError
from config import keycloak_openid
from models import UserInfo

class AuthService:
    @staticmethod
    def authenticate_user(username: str, password: str) -> str:
        
        # Autentica al usuario usando Keycloak y devuelve un token de acceso.
        
        try:
            token = keycloak_openid.token(username, password)
            return token["access_token"]
        except KeycloakAuthenticationError:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Nombre de usuario o contraseña inválidos",
            )

    @staticmethod
    def verify_token(token: str) -> UserInfo:
       
        try:
            user_info = keycloak_openid.userinfo(token)
            if not user_info:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED, 
                    detail="token invalido"
                )
            return UserInfo(
                preferred_username=user_info["preferred_username"],
                email=user_info.get("email"),
                full_name=user_info.get("name"),
            )
        except KeycloakAuthenticationError:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="No se pudieron validar credenciales",
            )
