#entrada= input('Voce quer fazer "logar" ou "deslogar "? ')

#if entrada == 'logar':     #OBS: if = se
    #print('Você acaba de logar') 
#elif entrada == 'deslogar':   #OBS: elif = se não se
    #print('Você acaba de deslogar')
#else:  # OBS: se não, else, necessita de : no final
    #print(' Voce nao escolheu nenhuma das opções, tente novamente')

 #-------------------------------------------------------------------------

# OBS: else depende do if, mas if nao depende do else.
# elif pode ser repetido varitas vezes
# else nao pode estar sozinho, depende do if, else e elif dependem do if

condicao = False
condicao1 = False
condicao2 = False
condicao3 = True


if condicao:
    print('condicao')
    print('condicao')
elif condicao1:
    print ('condicao1')  
elif condicao2:
    print ('condicao2')
elif condicao3:
    print ('condicao3')
else:
    print ('nenhuma condições foram concluidas')

if 10==10:
    print ('Outra condicao')

print ('fora da condicao')