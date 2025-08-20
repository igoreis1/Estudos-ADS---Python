"""
Faça um programa que peça ao usuario para digitar um numero inteiro,
informe se este numero é par ou impar. Caso usuario nao digite um,
numero inteiro, informe que nao é um numero inteiro.
"""

####################### REVISAR###############################################



entrada = (input (" Digite um numero: "))
# Pede ao usuário para digitar algo.
# O valor digitado é armazenado na variável entrada como uma string.


try:
    
    entrada_int= int(entrada) 
#Tenta converter a string digitada para um número inteiro usando int().
#Se a conversão falhar (por exemplo, se o usuário digitar "abc"),
# o Python lança uma exceção (erro) e o programa pula para o bloco ((except)).
    
    
    impar = entrada_int % 2 ==0
# Aqui está uma variável chamada impar (que, pelo nome, 
# você esperaria que sinalizasse se o número é ímpar, 
# mas na verdade verifica se o número é par).
# O operador % calcula o resto da divisão do número por 2.
#Se o resto for 0 (entrada_int % 2 == 0), significa que o número é par,
#  e impar recebe True.
# caso contrário, recebe False.
    
    
    
    impar_texto = 'impar'
#Inicializa a variável impar_texto com a string 'impar'

   
   
    if impar:
        impar_texto = 'par'
#Se impar for True (ou seja, o número é par), muda o texto para 'par'.
# Ou seja, o texto reflete o correto estado do número.

    
    
    print ( f'O numero {entrada_int} e {impar_texto}')
#Exibe a mensagem dizendo se o número digitado é par ou ímpar.



except:
    print('Você não digitou numero inteiro')

#Caso a conversão para inteiro falhe, essa mensagem é mostrada.

####################### REVISAR###############################################



    