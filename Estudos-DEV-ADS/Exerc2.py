nome='Igor Reis'
altura= 1.80
peso= 110
imc = peso / (altura * altura)
#imc=  (peso / altura ** altura)
#print(nome,'tem', altura ,'de altura', 'pesa', peso,'KG e tem', imc,'de IMC')

linha_1 = f'{nome} tem {altura:.2f} de altura'
linha_2 = f' {peso} kg com {imc:.2f} % de gordura'

# OBS: ((f-strings)) = f': formatação de string, exemplo  .2f (pula 2 casas)

print( linha_1 + linha_2)