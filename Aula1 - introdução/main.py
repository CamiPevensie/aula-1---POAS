#pip install fastapi uvicorn
#uvicorn main:app --reload (abre na porta 8000)
#python -m uvicorn main:app --reload
from fastapi import FastAPI

app = FastAPI()
@app.get('/')
def home():
    return {'mensagem':'Ollá'}

@app.get('/soma/{valor_a}/{valor_b}')
def soma(valor_a:int,valor_b:int):
    return{'Soma': valor_a+valor_b}

@app.get('/subtracao/{valor_a}/{valor_b}')
def subtracao(valor_a:int,valor_b:int):
    return{'Subtração': valor_a-valor_b}

@app.get('/divisao/{valor_a}/{valor_b}')
def divisao(valor_a:int,valor_b:int):
    return{'Divisão': valor_a/valor_b}

@app.get('/multiplicacao/{valor_a}/{valor_b}')
def multiplicacao(valor_a:int,valor_b:int):
    return{'Multiplicação': valor_a*valor_b}

@app.get('/raiz/{valor}')
def raiz(valor:int):
    if valor<0:
        return{'Não existe raiz quadrada para valores negativos!'}
    return{'Raiz quadrada': valor**0.5}