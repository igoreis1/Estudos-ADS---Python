# *********** Fatiamento de Strings *********

# 012345678
# Olá mundo
#-987654321 Obs: indice negativo vem de tras para frente

#Fatiamento [i:f:p] [::]  i= incio, f = fim , p = passo
#obs.: a função len retorna a quantidade de carcteres str



variavel = 'Olá mundo'
print(variavel[5]) #obs: letra u
print(variavel[-4]) #obs: letra u, negativo de tras para frente


#fatiamento da strings
print(variavel[3:]) #obs: ele fatia e mostra somente o 'mundo'
# porque o : vem depois ex [3:], se fosse ao contrario [:3] seria 'Olá'
print(variavel[:3])


print(variavel[-5-3])

# a função  len: serve para contar os caracteres das strings
print(len(variavel)) # obs: conta 9 caracteres, mas indices de 0 a 8


#função p = passo
print(variavel[0:9:1]) # obs: de 0 a 9 de pulando de 1 em 1 letra = Ola mundo
print(variavel[0:9:2]) #obs: de 0 a 9 pulando de 2 em 2 letra = Oámno

#obs: Se for em numero negativo, ele vai inverter a string: ex: odnum álO
print(variavel[::-1]) # = odnum álO
print(variavel[-1:-10:-1]) # = odnum álO