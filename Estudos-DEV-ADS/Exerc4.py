# pela ao usuario para digitar seu nome
# peça o usuario digitar sua idade
# se o nome e idade forem digitados:

#exiba:
   #seu nome
   #seu nome invertido
   #se nome contem (ou nao) espaços
   #seu nome tem quantas letras
   #primeira letra do seu nome
   #a ultima letra do seu nome

 # se nada dor digitado em nome ou idade:
 # exiba: "Desculpe, voce deixou campos vazios"  


entrada = input ('Digite o seu nome: ')
entrada1 = input ('Digite sua idade: ')

if entrada and entrada1:
    print ('Seu nome é', entrada)
    print ('Seu nome invetido é',entrada[::-1])
    if ' ' in entrada:
        print ('Seu nome contém espaços')
    else:
        print('Seu nome não contrm espaços')
    print('Seu nome tem',len(entrada),'letras')
    print('Primeira letra do seu nome é',entrada[0]) #0,1,2,3 - Igor
    print('Ultima letra do seu nome é',entrada[-1]) # -1 porque, rogI-1,-2,-3,-4

else:
    print('Desculpe você deixou campos vazios')