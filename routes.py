from fastapi import APIRouter, HTTPException
from database import SessionLocal
from sqlalchemy.exc import IntegrityError
from models import Usuario
from schemas import UsuarioCreate
from utils import limpar_cpf, validar_cpf, gerar_hash_senha

router = APIRouter()


@router.post("/usuarios")
def criar_usuario(usuario: UsuarioCreate):

    cpf = limpar_cpf(usuario.cpf)

    if not validar_cpf(cpf):
        raise HTTPException(
            status_code=400,
            detail="CPF inválido! Tente novamente."
        )

    senha_hash = gerar_hash_senha(usuario.senha)

    db = SessionLocal()

    try:
        novo_usuario = Usuario(
            nome_completo=usuario.nome_completo,
            email=usuario.email,
            senha=senha_hash,
            cpf=cpf
        )

        db.add(novo_usuario)
        db.commit()
        db.refresh(novo_usuario)

        return {
            "mensagem": "Usuário criado com sucesso!",
            "usuario_id": novo_usuario.id
        }

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="CPF ou Email já existente."
        )

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Erro inesperado no sistema. Tente novamente mais tarde."
        )

    finally:
        db.close()