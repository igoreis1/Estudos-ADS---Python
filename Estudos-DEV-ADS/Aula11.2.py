# OPERADORES DE COMPARAÇÃO (RELACIONAIS)

# OP  -------- signi -------- exemplo (true)
# >            maior          2>1
# >=           maior ou igual 2>=2
# <            menor          1<2  
# <=           menor ou igual  2<=2
# ==           igual           'a' == 'a'
# !=           diferente       'a' != 'b'
#_________________________
#maior = 2>1 
#maior_ou_igual = 2>=2
#menor = 1<2
#menor_igual = 2<=2
#igual = "a" == "a"
#diferente = "a" != "b"

#print (maior, maior_ou_igual, menor, menor_igual,igual, diferente )

# ______________________________________________________________
# OPERADORES LÓGICOS

# and = e
# or=  ou
# not = não

# OBS: and  - todas as condições precisam ser verdadeiras
# Se qualquer valor for considerado falso, a expressao inteira sera falsa.

# São considerados falsy (até onde estudei).
# 0,  0.0 ,'', False ( Quando é confrontando por bool)

# avaliação de curto circuito
#print (True and True and False) Resultado: False, todos ficam false
#print (True and '' and True) Res: Falase por causa do ''

# OBS: None = nao existe um valor, nao valor, nao existe.

entrada = input ("[E]ntrar [S]air: ")
senha_digitada = input ("Senha: ")
senha_permitida = '123'

if entrada == 'E' and senha_digitada == senha_permitida:
    print ('Entrar')

else:
   print (' Sair')