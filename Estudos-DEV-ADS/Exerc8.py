"""
Iterando strings com while
"""
'''
#       0123456789
nome = 'Igor Reis'
#       9876543210

contador = 0  #é o contador que aponta para a posição atual na string 
#(nome[0] é o primeiro caractere, nome[1] o segundo, etc.). 0=I, G=1, O=2,R=3...

resultado = "" # começa vazio; aqui vamos acumular as letras e asteriscos.

# OBS: sStrings (str) são imutáveis → se você cria nome = "Igor",
#  não tem como trocar só a letra I por outra.

while contador < len(nome): # o laço roda enquanto contador for menor que o tamanho da string.
#se nome tem 9 letras, os índices válidos são 0 a 9.
    resultado += nome[contador]  # pega a letra na posição atual e
    #concatena no final de resultado
    if contador < len(nome) -1:  # essa condição verifica se não é a última letra.
    #só se não for a última, colocamos um * depois; 
    # assim evitamos terminar com um asterisco extra no fim.
        resultado += "*" #adiciona o asterisco entre as letras 
        #(apenas quando a condição acima é verdadeira).
    contador += 1# avança para a próxima posição da string.
print (resultado)
'''

'''
OUTRA FORMA DE FAZER O EXERCICIO MAIS SIMPLIFICADO
'''

"""
Iterando strings com while
"""
#       012345678910
# nome = 'Luiz Otávio'  # Iteráveis
#      1110987654321

"""
nome = 'Maria Helena'  # Iteráveis

indice = 0
novo_nome = ''
while indice < len(nome):
    letra = nome[indice]
    novo_nome += f'*{letra}'
    indice += 1

novo_nome += '*'
print(novo_nome)
"""
"""
nome = 'Igor Reis'
numero_nome_inicio = 0
novo_nome = ''
while numero_nome_inicio < len(nome):
    letra = nome[numero_nome_inicio]
    novo_nome += f'*{letra}'
    numero_nome_inicio += 1

novo_nome += '*' 
print(novo_nome)
"""
#### REVISAR###


nome = 'Igor Reis'
letra_1 = 0
new_name = ''
# condições

while letra_1 < len(nome): # 012345678 = Igor Reis
    resultado = nome [letra_1] # 0 = 1, 1 = G, 2= O, 3=R, 4= , 5=R, 6=e, 7=i, 8 =s
    new_name += f'*{resultado}'
    letra_1 += 1 # letra1 = 0,  + 1 = letra1 = 1, letra1 = 1 +1 = 2
new_name += '*'  # '*I', repete ate o fim da letra do nome
print(new_name)