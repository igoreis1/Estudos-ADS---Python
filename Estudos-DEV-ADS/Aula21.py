# Em for tambem se usa else, if, break etc.
'''
for normalmente é usado para coisas que voce sabe o fim.
'''

for i in range (10): # i, j normalmente é usado para representar numeros
    if i == 2:
        print(' i é 2, pulando')
        continue

    if i == 8:
        print('i é 8, seu else nao exec')
        break
    for j in range (1,3):
        print(i,j)
else:
    print(' For completo com sucesso!')
