"""
Faça um jogo para o usuário adivinhar qual
a palavra secreta.
- Você vai propor uma palavra secreta
qualquer e vai dar a possibilidade para
o usuário digitar apenas uma letra.
- Quando o usuário digitar uma letra, você 
vai conferir se a letra digitada está
na palavra secreta.
    - Se a letra digitada estiver na
    palavra secreta; exiba a letra;
    - Se a letra digitada não estiver
    na palavra secreta; exiba *.
Faça a contagem de tentativas do seu
usuário.
"""
palavra_secreta = 'Igor'.lower()
letras_descobertas = ['*'] * len(palavra_secreta)
tentativas = 0 

print("=== Jogo da Palavra Secreta ===")
print("Descubra a palavra secreta!\n")


while True:
    entrada = input('Digite apenas uma letra: ').lower()
    tentativas += 1

    if len(entrada) > 1:
        print('Digite apenas uma letra:')
        continue
    
    if entrada in palavra_secreta:
        for i,l in enumerate(palavra_secreta):
            if l == entrada:
                letras_descobertas[i] = entrada
    # FORMA DO PROFESSOR NO CODIGO:
    
    #if entrada in palavra_secreta:
    #       letra_acertada += letra_digitada 
    #for letra_secreta in palavra_secreta:
    #   if palavra_secreta in letra_acertada:
    #      print(palavra_secreta)
    #else:
    # print('*')


    else:
        print('Letra não encontrada')
    
    progresso = ''.join(letras_descobertas)
    print('Palavra: ', progresso)

    if progresso == palavra_secreta:
        print(' Parabéns! Você descobriu a palavra secreta!')
        print('Numero de tentativas:', tentativas)
        break


#OBS: O in é um operador de verificação.
#  Ele serve para checar se um valor existe dentro de outro.