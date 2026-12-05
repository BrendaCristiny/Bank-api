from sqlalchemy import Column, String, Integer, ForeignKey, Date, DateTime, Numeric
from database import Base
from datetime import datetime
from sqlalchemy.orm import relationship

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

    conta = relationship( "Conta", back_populates="usuario", uselist=False, cascade="all, delete-orphan" )

class Conta(Base):
    __tablename__= "contas"
    id = Column (Integer, primary_key=True, autoincrement=True)
    numero_conta = Column(String(8), unique=True, nullable=False) 
    agencia = Column(String(4),  nullable=False, default="0001")
    saldo = Column(Numeric(10,2), nullable=False, default=0)
    data_criacao = Column(DateTime, default=datetime.utcnow)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), unique= True, nullable=False)
    usuario = relationship("Usuario", back_populates="conta")

    #prox; criar automaticamente a conta ao ter um novo usuario