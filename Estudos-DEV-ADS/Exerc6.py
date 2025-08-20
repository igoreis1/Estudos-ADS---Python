"""
Faça um programa que pergunte a hora ao usuário e, baseando-se no horário 
descrito, exiba a saudação apropriada. Ex. 
Bom dia 0-11, Boa tarde 12-17 e Boa noite 18-23.
"""

horario =( input ('Qual é a hora?  '))
# Recebe a entrada do usuário como texto (string)

try:
    relogio = int (horario)
# Tenta executar o bloco abaixo e, se der erro, pula para o except
    
    if 0 <= relogio <=11:
        print ('Bom dia')
# Verifica se o valor está entre 0 e 11 (inclusive)
    
    elif 12<= relogio <= 17:
        print('Boa tarde')
# Se não, verifica se o valor está entre 12 e 17 (inclusive)
    
    elif 18<= relogio <=23:
        print (' Boa noite')
# Se não, verifica se o valor está entre 18 e 23 (inclusive)     
    
    else:
        print(' Não existe essa hora')
# Se o valor não estiver entre 0 e 23, essa mensagem é exibida

except:
    print ('Não foi detectado um numero inteiro, digite novamente')
    # Caso a conversão para inteiro falhe (ex: usuário digitou texto)
    # , executa esse bloco