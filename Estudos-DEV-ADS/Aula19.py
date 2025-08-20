"""
############### While/else ##########
string = 'Valor qualquer'

i=0
while i < len(string):
    letra = string[i]
    
   # if letra == '':
   # break
#### Caso  tenha um break antes do else, o else nao exec.

    print(letra)
    i += 1
else:  
    print('else foi executado')
print('Fora do while')

"""
##-------------------------------------------------------------------------------------#

#OBS:  O Python é uma linguagem de programação multiparadrigma
# python foi criado por Guido van Rossum.

# Qual a letra apareceu mais nessa frase.

frase = 'O Python é uma linguagem de programação multiparadrigma, /' \
' python foi criado por Guido van Rossum'.lower() # olhar com todas as letras minisculas.
"""
print(frase.count('o'))
print(frase.count('a'))
print(frase.count('i'))
print(frase.count('e'))
print(frase.count('u'))

"""
i = 0
apareceu_mais_vezes = 0
letra_que_apareceu_mais_vezes =''

while i < len(frase):
    letra_atual = frase[i]

    if letra_atual == ' ':  # condição que o espaço entre a letras nao seja contabilizado,
# na contagem  de letras.       
        i += 1
        continue

    contagem_de_letras = frase.count(letra_atual)  # .count é que faz a contagem 
    # de frase ou letras

    if apareceu_mais_vezes < contagem_de_letras:
        apareceu_mais_vezes  = contagem_de_letras
        letra_que_apareceu_mais_vezes = letra_atual

    i += 1
print('Letra que apareceu mais vezes é: ' f'"{letra_que_apareceu_mais_vezes}" que apareceu '
      f'{apareceu_mais_vezes}x')


# OBS: se tiver letras empatadas a primeira letra da frase que vai ser selecionada.
  