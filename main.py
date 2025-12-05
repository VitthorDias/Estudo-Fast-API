from fastapi import FastAPI
from dotenv import load_dotenv
import os

from routes.order_routes import order_router
from routes.auth_routes import auth_router

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")

app = FastAPI()

app.include_router(auth_router)
app.include_router(order_router)
# Para rodar o código, executar no terminal: uvicorn main:app --reload

# endpoint:
# /ordens

#  --> Rest APIs <--
# Get -> Leitura
# Post -> Enviar/Criar
# Put/Patch -> Edição
# Delete -> Deletar
