podio = ["Ana","Bruno","Carla"]

# O argumento start=1 faz a contagem começar no 1 em vez de 0
# O enumerate traz no resultado (número,elemento)
for posicao, atleta in enumerate(podio,start=1):
    print(f"{posicao}º lugar: {atleta}")