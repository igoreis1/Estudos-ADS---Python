entrada=  input ('[E]ntrar [S]air: ')
senha_digitada = input('Senha: ')


senha_permitida = '1234'
print('Login feito com sucesso')


if entrada ==  'E' and senha_digitada == senha_permitida:
    print ('Entrar')
else:
    print ('Sair')

#avaliação curto circuito, avalia cada parte para no falso.
print(True and True and False) #false
print(True and True and True) #true
print(bool('')) #false
print(bool(' ')) #true
print(bool(0)) #false
print(bool(0.0)) #false

variavel_a = 1 or 0
variavel_b = 0 or 1
print(variavel_a, variavel_a)