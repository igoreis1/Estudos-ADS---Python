
numero_digitado_1 = int ( input ('Digite um numero: ' ))
numero_digitado_2 = int (input ('Digite outro numero:'))

print ('Escolha uma função: ')
print ('+ para soma')
print ('- para subtração')
print ('* para mutiplicação')
print ('/ para divisão')

operacao = input ( 'Digite a operação: ')

if operacao == '+':
    resultado = numero_digitado_1 + numero_digitado_2

elif operacao == '-':
    resultado = numero_digitado_1 -numero_digitado_2 

elif operacao == '*':
    resultado = numero_digitado_1 * numero_digitado_2 

elif operacao == '/':
    if numero_digitado_2 != 0:
        resultado = numero_digitado_1 / numero_digitado_2
    else:
        "Erro: divisao por zero"

else: resultado = 'operação invalida'

print  ('Resultado: ', resultado) 
