#pip install fastapi uvicorn
#uvicorn main:app --reload (abre na porta 8000)

from fastapi import FastAPI

app = FastAPI()
@app.get('/')
def home():
    return {'mensagem':'Ollá'}

    