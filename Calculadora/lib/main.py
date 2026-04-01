from utils import *
from file import *
from operations import *
from time import sleep
import os

nome='hist.txt'
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
arq = os.path.join(BASE, nome)

if not locateFile(arq):
    createFile(arq)

while True:
    resp=menu(['Nova conta','Histórico de Operações','Apagar Histórico','Sair'])
    if resp==1:
        expr=input('Digite a expressão: ')
        resultado= calcularExpressao(expr)
        print(f'\033[32mResultado: {resultado}\033[m')
        sleep(2)
        if not isinstance(resultado,str):
            saveOperation(arq, expr, resultado)
            sleep(2)
    elif resp==2:
        showHist(arq)
        sleep(2)
    elif resp==3:
        clear(arq)
        sleep(2)
    elif resp==4:
        cabeçalho('ENCERRANDO CALCULADORA')
        break
    else:
        print('\033[31mOpção inválida!\033[m')