#Introdução ao try/except
#try -> 'tentar' exec o codigo, caso ocorra erro ele vai capturar o erro.
#except -> ocorreu algun erro, tentar exec 

#Exemplo> 

numero_str = input (' Dobrar o numero que digitar:  ')
try:  # Tenta executa o codigo abaixo
    print('STR:', numero_str)
    numero_float= float(numero_str)
    print ('FLOAT:', numero_float)
    print (f'O Dobro de {numero_str} e {numero_float*2: .2f}')
except: # Se ocorrer algum erro dentro do try, ele vai para o except.
    print('Isso não é um numero')  
# Quando ocorre o erro em vez de quebrar o terminal, ele avisa uma mensagem
# como se fosse else, mas seria o except que avisa que naquele formato não
# é possivel obter o tal resultado.

#.is digit, checa se o usuario digitou apenas numeros.
# o if nao evitar que aconteça os erros,conhecido como exceções



#if numero_str.isdigit(): 
#    numero_float= float(numero_str)
#    print (f'O Dobro de {numero_str} e {numero_float*2: .2f}')
#else:
#    print('Isso não é um numero')





