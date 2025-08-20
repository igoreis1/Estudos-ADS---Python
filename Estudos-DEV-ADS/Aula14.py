
#-----------------------------------------------------
#***********Inteporlação basica de Strings**************

#s-string - %s
# d e i -int - %i ou %d
# f-float- %f
# x e X - Hexadecimal ( ABCDEF0123456789) ex: %x ou %X

#OBS: interpolação em strings com %
# add % e o s- de string, ou f- float ou i- inteiro para formatar melhor
# o seu codigo. 


nome = "Igor"
preco = 5.500
variavel = '%s, o preço é de R$%.3f'% (nome, preco) 
# obs: %s = string = nome,  %.3f - float e mostar 3 casas = preço = 5.(500= 3 casas)
print(variavel)
print('O hexadecimal de %d e %2X' % (11,12))

#***********Formatação básica de Strings**************

#s-string - 
# d e i -int 
# f-float- 

# .<numero de digitos> f
# x ou X - hexadecimal
# (caractere) (><^) (quantidade)
# > - Esquerda
# < - Direita
# ^ - Centro
# = Força o numero a aparecer antes do zero.

# sinal - + ou -
# Ex.: 0>-100,.1f
# Conversion flags - !r !s !a

variavel_1= 'ABCD'

print(f'{variavel_1}')
print(f'{variavel_1:>10}') # obs: pula 10 casas para esquerda
print(f'{variavel_1:<10}') # obs: pula 10 casas para direita
print(f'{variavel_1:^10}') # obs: divide duas casa para ficar no meio

print(f'{1112.1992:0=+10,.2f}') 
# obs: o 0 é para estar onde as casa pulariam.
# obs1: o + aparece por padrao, mas se quiser fique mostrando positivo
# no caso de negativo é obrigado a mostar.
# obs: , parar separar 1 casa de numeros
#obs: .1f mostar uma casa depois do . ex: 112 '.2', 2.f ex: +01,112.20