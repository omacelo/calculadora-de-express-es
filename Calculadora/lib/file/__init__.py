from utils import *
from operations import *
from datetime import datetime
import os

def locateFile(nome):
    '''-> LOCALIZA O ARQUIVO
        :param nome: nome do arquivo
    '''
    return os.path.exists(nome)
    
    
def createFile(nome):
    try:
        open(nome, 'wt+').close()
    except:
        print('ERRO: Houve um problema ao criar o arquivo')
    else:
        print(f'{nome} criado!')

def saveOperation(nome,expr,resultado):
    '''-> SALVA OPERAÇÃO
        :param nome: Nome do arquivo
        :param expr: Expressão inserida pelo usuário
        :param resultado: Resultado da expressão
    '''
    agora = datetime.now().strftime('%d/%m/%Y %H:%M:%S')
    if isinstance(resultado, float):
        resultado = round(resultado, 4)
    with open(nome, 'a') as f:
        f.write(f'[{agora}] {expr} = {resultado}\n')

def showHist(nome):
    cabeçalho('HISTÓRICO')
    with open(nome, 'r') as f:
        conteudo=f.read()
    if conteudo:
        print(conteudo)
    else:
        print('\033[31mHistórico vazio!\033[m')

def clear(nome):
    open(nome, 'w').close()
    print('\033[32mHistórico apagado!\033[m')