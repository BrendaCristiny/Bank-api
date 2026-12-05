from fastapi import APIRouter, HTTPException, Depends
from database import SessionLocal
from sqlalchemy.exc import IntegrityError
from models import Usuario, Conta
from schemas import UsuarioCreate, UsuarioLogin
from utils import limpar_cpf, validar_cpf, gerar_hash_senha, validar_senha
from auth import criar_token, verificar_token
from fastapi.security import OAuth2PasswordRequestForm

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
            cpf=cpf,
            data_nascimento=usuario.data_nascimento,
            genero=usuario.genero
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
            detail="Há algum dado incorreto, já existente, ou nulo."
        )

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Erro inesperado no sistema. Tente novamente mais tarde."
        )

    finally:
        db.close()

@router.post("/login")
def login(usuario: UsuarioLogin):

    db = SessionLocal()

    try:
        usuario_db = (
            db.query(Usuario)
            .filter(Usuario.email == usuario.email)
            .first()
        )

        if usuario_db is None:
            raise HTTPException(
                status_code=401,
                detail="E-mail ou senha inválidos."
            )

        if not validar_senha(usuario.senha, usuario_db.senha):
            raise HTTPException(
                status_code=401,
                detail="E-mail ou senha inválidos."
            )

        token = criar_token(usuario_db.id)
        return {
            "access_token": token,
            "token_type": "bearer"
        }


    finally:
        db.close() 

@router.get("/usuarios/me")
def ver_meu_perfil(usuario_logado: Usuario = Depends(verificar_token)):
    return {
        "id": usuario_logado.id,
        "nome_completo": usuario_logado.nome_completo,
        "email": usuario_logado.email
    }

@router.post("/login-form")
def login_form(dados: OAuth2PasswordRequestForm = Depends()):
    return login(UsuarioLogin(email=dados.username, senha=dados.password))