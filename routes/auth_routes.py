from fastapi import APIRouter, Depends, HTTPException
from models import Usuario
from dependencies import pegar_sessao
from security import bcrypt_context
from schemas import UsuarioSchema
from sqlalchemy.orm import Session

auth_router = APIRouter(prefix="/auth", tags=["auth"]) # dominio/auth

@auth_router.get("/")
async def autenticar():
    """
    Essa é a rota padrão de autentificação do sistema.
    """
    return {"mensagem": "Você acessou o autenticador!"}

@auth_router.post("/criar_conta")
async def criar_conta(usuario_schema: UsuarioSchema, session: Session = Depends(pegar_sessao)):
    usuario = session.query(Usuario).filter(Usuario.email==usuario_schema.email).first()

    if usuario:
        # Caso já exista algum usuário com o email
        raise HTTPException(status_code=400, detail="E-mail de usuário já cadastrado!")
    else:
        # Casa não exista algum usuário com email
        senha_criptografada = bcrypt_context.hash(usuario_schema.senha)
        novo_usuario = Usuario(usuario_schema.nome, usuario_schema.email, senha_criptografada)
        session.add(novo_usuario)
        session.commit()

        return {"mensagem": f"Cadastro no {usuario_schema.email} realizado com sucesso!"}
