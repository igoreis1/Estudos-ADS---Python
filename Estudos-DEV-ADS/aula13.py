#entrada=  input ('[E]ntrar [S]air: ')
#senha_digitada = input('Senha: ')


#senha_permitida = '1234'
#print('Login feito com sucesso')

#if (entrada == 'E' or entrada == 'e') and senha_digitada == senha_permitida:
#    print ('Entrar')

#else:
##    print ('Sair')


#0 1 2 3 4 5

#O t á v i o

#6-5-4-3-2-1


#in = esta,  Vio in nome ? sim. tem no nome (True)
#no in = não esta ,  Vio in not nome? Nao, na verdade esta (False)

nome= 'Otávio'
print(nome[2])
print(nome[-4])

print('á' in nome) #true
print('y'in nome) # false
print(10 * '-')
print('Otá' not in nome) # false
print('gor' not in nome) # true

nome = input ('Digite um nome: ')
encontrar = input ('O que deseja encontrar: ')

if encontrar in nome:
    print (f' {encontrar} esta em {nome}')
else:
    print(f'{encontrar} não esta em {nome}')   