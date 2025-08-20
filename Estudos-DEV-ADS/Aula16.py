# INF IMPORTANTES
# CONSTANTES = "Variaveis" que nao vao mudar
# Muitas condições no mesmo if (ruim)
#       <- Contagem de complexidade (ruim)

velocidade = 60 # velocidade carro
local_carro = 90 # local em que o carro esta na estrada

#OBS: Variavel em acordo com os devs em maiusculo "RADAR_1" nunca muda

RADAR_1= 60 # velocidade maxima do radar 1
LOCAL_1= 100 # local onde o radar 1 esta
RADAR_RANGE = 1 # A distancia que o radar pega


velocidade_do_carro_passou_rada1 = velocidade >= RADAR_1
carro_passou_no_radar1 = local_carro >= (LOCAL_1 -RADAR_1) and \
local_carro <=(LOCAL_1 + RADAR_1)

carro_multado_radar1 = carro_passou_no_radar1 and velocidade_do_carro_passou_rada1

if carro_passou_no_radar1:
    print ("Carro passou no radar1")

if velocidade_do_carro_passou_rada1:
    print ("Velocidade passou no radar1")

if carro_multado_radar1:
    print('Carro multado')