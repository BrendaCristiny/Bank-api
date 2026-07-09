from fastapi import FastAPI
from routes import router

app = FastAPI()

@app.get("/")
def home ():
    return {"mensagem": "Api está rodando"}

#Rodar a api:  py -m uvicorn main:app --reload 

app.include_router(router)