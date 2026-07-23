from pydantic import BaseModel, Field, EmailStr
from datetime import date

#Aqui é como a API espera receber um usuário...:

class UsuarioCreate(BaseModel):
    nome_completo:str =  Field(
        min_length= 2, 
        max_length= 100,
        description= "Nom completo do usuário",
        example="Nome Sobrenome"
        )
    email:EmailStr
    senha:str =  Field(min_length= 8, max_length= 100)
    cpf:str 
    genero:str
    data_nascimento:date = Field(
    description="Data de nascimento do usuário.",
    examples=["2005-08-10"]
    )

"""class UsuarioResponse(BaseModel):
    nome_completo:str
    email:str
    cpf:str

vou deixar como comentário, pois pensando melhor, faz mais sentido criar um schema de resposta na hora da criação da conta, não do usuario.
    
    """

class UsuarioLogin(BaseModel):
    email: EmailStr
    senha: str