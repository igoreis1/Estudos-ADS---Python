#nome='Igor Reis'
#altura= 1.80
#peso= 108
#imc=  (peso / altura ** altura)

#inha_1= f'{nome} tem {altura:.2f} de altura,'
#linha_2= f'pesa {peso} quilos e seu IMC é:'
#linha_3= f'{imc:.2f} de gordura'
#print(linha_1)
#print(linha_2)
#rint(linha_3)

nome='Luiz'
idade= 23
string= 'nome={} idade={}'

formato=string.format(nome,idade)

print(formato)

nome = "Igor Reis"
idade = 32
maior_de_idade = idade >= 18

print(' Nome:', nome , "Idade" , idade)
print(' È maior de idade ?', maior_de_idade)

#------------------------------------------------------------
# FORMATAÇÃO DE STRINGS - FORMAT

a = "AAAA"  #0
b = "BBBB"  #1
c = 1.1     #2 

string ='a={0} b={1} c={2:.2f}' # OBS: :2f - 1.(10) mostra as duas casas

formato = string.format(a, b, c)

# obs: quando buscar algo que nao tem, significa esta fora do range
# OBS: Tudo em pyton é um objeto.

print (formato)
