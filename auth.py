from jose import jwt, JWTError 
from dotenv import load_dotenv
import os
from datetime import datetime, timedelta, UTC
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends, HTTPException
from database import SessionLocal
from models import Usuario

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))

oauth2_scheme = OAuth2PasswordBearer (
    tokenUrl= "login-form"
)

def criar_token(usuario_id: int) -> str:

    data_expiracao = datetime.now(UTC) + timedelta(
    minutes=ACCESS_TOKEN_EXPIRE_MINUTES
)
    payload = {
        "sub": str(usuario_id),
        "exp": data_expiracao
    }

    token = jwt.encode (
        payload, 
        SECRET_KEY, 
        algorithm=ALGORITHM
    )
    return token

def verificar_token(
    token: str = Depends(oauth2_scheme)
):
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        usuario_id = payload.get("sub")

        if usuario_id is None:
            raise HTTPException(
                status_code=401,
                detail="Não autorizado."
            )

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail= "Não autorizado."
        )
    
    db = SessionLocal()

    try:
        usuario_jwt = (
            db.query(Usuario)
            .filter(Usuario.id == usuario_id)
            .first()
        )
        if usuario_jwt is None:
            raise HTTPException(
                status_code=401,
                detail="Não autorizado."
            )
        return usuario_jwt

    finally:
        db.close()

