
##### TABUADA 1 a 10 de Mutiplicação #######

primeirao_numero_tabuada = 1  # Primeiro numero que vai começar a tabuada

while primeirao_numero_tabuada <= 10 : # Garante que ele vai do 1 até o 10.
    mult = 0 # Multiplicação começa com 0.

    while mult <= 10: #A condição mult <= 10 garante que ele vai multiplicar de 0 até 10.
        print (f"{primeirao_numero_tabuada} X {mult} = {primeirao_numero_tabuada * mult}")
        mult += 1 # A cada volta, o mult aumenta 1 (mult += 1)
        #até chegar em 11 — aí o loop para.

    print() # pular uma linha para cada conjunto de operação.
    primeirao_numero_tabuada += 1



