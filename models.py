from sqlalchemy import Column, String, Integer, Boolean, Float, ForeignKey, Date, DateTime
from database import Base
from datetime import datetime

#classes. Aqui é como o banco de dados vai guardar...:

class Usuario(Base):
    __tablename__= "usuarios"
    id = Column(Integer, primary_key= True, autoincrement=True)
    nome_completo = Column(String(100), nullable=False)
    email = Column(String(100),unique=True, nullable=False) #colocaria index=true se fosse um sistema maior.
    senha = Column(String(100), nullable=False)
    cpf = Column(String(11), unique= True, index= True, nullable=False)
    data_nascimento = Column(Date, nullable=False)
    genero = Column(String(15), nullable=True)
    data_criacao = Column(DateTime, default=datetime.utcnow)