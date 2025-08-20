"""
 Flag (Bandeira)  - Marcar um local
None = Nao Valor
 is e is not = (é) ou (nao é) (tipo, valor, identidade)
 id=  identidade
"""

condicao = True
passou_no_if=None

if condicao:
    passou_no_if = True # codigo ruim, variavel dentro if,elif e else.
    print('Faça algo')

else:
    print('Não faça algo')

print(passou_no_if,passou_no_if is None)
print(passou_no_if, passou_no_if is not None)

