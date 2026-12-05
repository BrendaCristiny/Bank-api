from validate_docbr import CPF
import bcrypt
import random

cpf_validator = CPF ()

def validar_cpf(cpf: str) -> bool:
    cpf = ''.join(filter(str.isdigit, cpf))
    return cpf_validator.validate(cpf)

def limpar_cpf(cpf:str) -> str:
    cpf_limpo = ''.join(filter(str.isdigit, cpf))
    return cpf_limpo

def gerar_hash_senha(senha:str) -> str:
    senha_bytes = senha.encode()
    salt = bcrypt.gensalt()
    hash_bytes = bcrypt.hashpw(senha_bytes, salt)
    hash_str = hash_bytes.decode()
    return hash_str

def validar_senha(senha:str, hash_armazenado:str) -> bool:
    senha_bytes = senha.encode()
    hash_bytes = hash_armazenado.encode()
    return bcrypt.checkpw(senha_bytes, hash_bytes)

def gerar_numero_conta() -> str:
    return str(random.randint(10000000,99999999))