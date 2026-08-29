#Entrada
nome = input("Digite seu nome completo: ")
velocidade = float(input("Digite sua velocidade: "))
distancia = float(input("Digite sua distância: "))
#Processo
tempo_em_horas = distancia / velocidade
tempo_em_dias = tempo_em_horas / 24
#Saída
print(f"Olá astronauta {nome} seja bem-vindo à simulação!")
print(f"Sua viagem terá uma distância de {distancia} km")
print(f"Com velocidade média de {velocidade} km/h")
print(f"O tempo estimado é: {tempo_em_horas:.2f} horas")
print(f"Isso corresponde a {tempo_em_dias:.2f} dias")