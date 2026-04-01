import math
import re

'''REMANESCENTE DA CALCULADORA PADRÃO
def soma(a,b):
    return f'{a+b}'

def sub(a,b):
    return f'{a-b}'

def div(a,b):
    try:
        num=a/b
    except ZeroDivisionError:
        print('\033[31mERRO: Divisão por zero\033[m')
        return 0
    else:
        return f'{num}'
    
def potencia(a, b):
    return a ** b

def raiz(a):
    if a < 0:
        return 'Erro: raiz de número negativo!'
    return math.sqrt(a)

def modulo(a, b):
    return a % b

def logaritmo(a):
    if a <= 0:
        return 'Erro: logaritmo de número não positivo!'
    return math.log(a)

def multi(a,b):
    return f'{a*b}'''

def calcularExpressao(expr):
    # Etapa 1 de proteção: Não permite que a expressão seja grande demais.
    if len(expr) > 100:
        return 'Expressão muito longa!'
    # Etapa 2 de proteção: Só permite dígitos e operações matemáticas com letra MINÚSCULA.
    permitidos = r'[\d\s\+\-\*\/\.\(\)]+'
    funcoes = r'(sqrt|log|sin|cos|tan|pi)'
    padrao = f'^({permitidos}|{funcoes})*$'
    # Etapa 3 de proteção: Avalia se existe alguma chamada de builtin do python e não permite.
    if re.fullmatch(padrao, expr):
        try:
            resultado = eval(expr, {"__builtins__": {}}, vars(math))
            if isinstance(resultado, float):
                resultado = round(resultado, 4)
            return resultado
        # Prevê divisão por zero.
        except ZeroDivisionError:
            return 'Erro: divisão por zero!'
        # Preve outro erro.
        except:
            return 'Expressão inválida!'
    else:
        # Caso existam builtins, ou algum outro caracter que tenha alguma irregularidade ele para.
        return 'Caracteres não permitidos!'