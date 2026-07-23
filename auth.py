from jose import jwt 
from dotenv import load_dotenv
import os
from datetime import datetime, timedelta, UTC

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))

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