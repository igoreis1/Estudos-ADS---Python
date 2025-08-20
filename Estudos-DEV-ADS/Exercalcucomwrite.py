### BEM DIFICIL, PORQUE TEM VARIAS EXECEÇÕES ###


while True:
    num1 = input('digite o primeiro Num: ')
    num2 = input('digite o segundo Num: ')
    operador = input('digite o op: ')    
    
    
    numeros_validos = None
    num1_float = 0
    num2_float = 0
    
    try:
        num1_float = float(num1)
        num2_float = float(num2)
        numeros_validos = True
    except:
        numeros_validos = None
    
    if numeros_validos is None:
        print('Algum numero não é valido')
        continue

    operadores_permitidos = '+ - / *'

    if operador not in operadores_permitidos:
        print('Operador invalido')
        continue
    
    if len(operador) > 1:
        print('Digite apenas um operador')
        continue

    print ('Resultado: ')
    if operador == '+':
        print (f'{num1_float} + {num2_float} =', (num1_float + num2_float))
    elif operador == '-':
        print (f'{num1_float} - {num2_float} =', (num1_float - num2_float))
    elif operador == '/':
        print (f'{num1_float} / {num2_float} =', (num1_float / num2_float))
    elif operador == '*':
        print (f'{num1_float} * {num2_float} =', (num1_float * num2_float))
    else:
        print('Deu erro')
    
    sair = input ('Deseja sair? [s]im: ').lower().startswith('s')
    if sair is True:
        print ('Voce saiu,',sair)
        break
    

