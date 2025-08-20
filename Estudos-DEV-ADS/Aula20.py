## Laços de repetição while e for, os dois sao de repeetição, mas com diferenças.
### OBS: Você utiliza o while, quando nao sabe quantas repetições vao ter.###

'''
while:

texto = 'Python'

i=0
tamanho_string= len (texto)

while i < tamanho_string:
    print(texto[i])
    i += 1

'''


### for, é muito mais simples. OBS: for significa : 'para'.

#Em Python, um iterável é um objeto que pode ser usado em um loop for ou 
# com outras funções que trabalham com sequências.Em termos mais simples,
# um iterável é qualquer objeto que pode ser percorrido, elemento por elemento.
#  Isso significa que ele possui um método __iter__() que retorna um iterador ou
# um método __getitem__() com indexação semântica de sequência
"""
texto = 'Python'
#para cada letra em texto, exiba na tela a letra.
novo_texto = ' '
for letra in texto:
    novo_texto += f'*{letra}'
    print (letra)
print(novo_texto + '*')
"""

#-----------------------------------------------------------------------------------------

'''
For + Range
range -> range(start, stop, step)
start = inicio
stop = parar
step = pular



numeros = range(2,10,2) 
# se o step for negativo, o final tem que ser negativo. ( 0, -10.-1)
# 2 inicio, 10 fim, 2 pular!
# 5 a 10 na verdade vai de 5 a 9, 
# se quiser que apareça 10 tem que ser 11, porque começa do 0.

for numero in numeros: 
# depois do for voce declara uma novo itervavel para obter o resultado.
     print(numero)

     '''
#-----------------------------------------------------------------------------------------

# Como o '' for'' funciona.
'''
Iterável -> str, range, etc
Iterador -> quem sabe entregar um valor por vez
next -> me entregue o proximo valor
iter -> me entregue seu iterador
'''

# o iteravel pede ao iterador para entregar o valor, solicitado.

texto = iter ('Igor') #iteravel
iteratador = iter(texto) # iterador

'''
entenda o que o for faz:

for letra in texto
for (iteratador = iter(texto)) in (texto = iter ('Igor'))
for (iterador) in (iteravel)

em resumo esse for são iguais, são somente um destrinchamento do código.

'''
# é a mesma coisa de __iter__()

print(texto.__next__()) 
print(next(texto))
# __next__()= next
# o next entrega o prox valor. Após acavar ele da erro,
# parar a interação.

# em codigo seria assim:

while True:
    try:
        letra = next(iteratador)
        print(letra)
    except StopIteration:
        break

# o que seria muito mais facil em for:

for letra in texto:
    print(letra)