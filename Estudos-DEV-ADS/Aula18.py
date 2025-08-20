# Documentação do Python
"""""
LINK:
http://docs.python.org/pt-br/3/library/stdtypes.html

OBS: DOCUMENTAÇÃO DOS CODIGOS DE PYTON É BEM IMPORTANTE FICAR DUVIDA,
AQUI É FAIL ACHAR: EX: IS, NOT, IS NOT ETC.


Imutaveis que vimos: str, int, float, bool


#--------------------------------------------------------------------


Repetições
while (enquanto)
Executa uma ação enquanto uma condição for verdeira.



condicao = True

while condicao:  # loop infinito, pode travar o pc, pois o codigo nao vai parar
                 # até ter uma condição false.
    print(1)
    print(2)
    print(3)

    break #para o loop.


#-----------------------------------------------------------------------------

condicao = True

while condicao:
    nome = input('Qual o seu nome: ')
    print(f'Seu nome é {nome}')

    if nome =='sair':
        print('finalizado')
        break

# a condição só exec porque é True, se for false nao exec.


#--------------------------------------------------------------------------------

contador = 0

while contador < 10: # 0 é menor que 10
    contador = contador +1 # conta de 1 em 1.
    print(contador)
print('Acabou')


# Todos operadores de atribuição podem ser combinados com while.
# =
#  +=
#  -=
#  /= divisao
#  //= divisao inteira
#  **= porenciação
#  %= modulo
contador = 10 # conta dez vezes

contador *= 2 # resultado: 2222222222
# outro resultado sem '' no contador = 10*2 = 20
print(contador)


#---------------------------------------------------------------------

#continue : OBS: pula a contagem

contador = 0

while contador <= 100: 
    contador += 1

    if contador == 6:
        print('não vou mostrar o 6')
        continue

    if contador >= 10 and contador <= 27:
        print('Não vou mostar o',contador)
        continue
    
    print(contador)

    if contador == 40:
        break
print('Acabou')

"""