
def leiaInt(msg):
  '''-> VERIFICA SE O NÚMERO DIGITADO É INTEIRO:

      :param msg: Mensagem avaliada, enviada pelo usuário.
      
      Se a mensagem não for um número inteiro, retorna número inválido e pede input novamente.
      Caso o usuário encerre o processo do programa, retorna interrupção.
  '''
  while True:
    try:
      num=int(input(msg))
    except ValueError:
      print('\033[31mERRO: Por favor, digite um número válido.\033[m')
      continue
    except KeyboardInterrupt:
      print('\033[31mO usuário interrompeu a operação.\033[m')
      return 0
    else:
      return num
    
def linha(tam=42):
   return '-'*tam

def cabeçalho(txt):
   print(linha())
   print(txt.center(42))
   print(linha())

def menu(lista):
    cabeçalho('CALCULADORA v1.1')
    c=1
    for item in lista:
        print(f'\033[31m{c}\033[m - \033[34m{item}\033[m')
        c+=1
    print(linha())
    op=leiaInt('Sua opção: ')
    return op