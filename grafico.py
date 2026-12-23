import matplotlib.pyplot as plt

round1_topuria = {
    "nround": 1,
    "golpes_acertados" : 29,
    "golpes_tentados" : 58,
    "cabeca_tentados": 48,
    "cabeca_acertados": 19,
    "corpo_tentados": 7,
    "corpo_acertados": 7,
    "perna_tentados": 3,
    "perna_acertados": 3
}

round2_topuria = {
    "nround": 2,
    "golpes_acertados" : 44,
    "golpes_tentados" : 60,
    "cabeca_tentados": 30,
    "cabeca_acertados": 19,
    "corpo_tentados": 29,
    "corpo_acertados": 24,
    "perna_tentados": 1,
    "perna_acertados": 1
}

round3_topuria = {
    "nround": 3,
    "golpes_acertados": 7,
    "golpes_tentados": 15,
    "cabeca_acertados": 5,
    "cabeca_tentados" : 12,
    "corpo_acertados": 2,
    "corpo_tentados": 3,
    "perna_acertados": 0,
    "perna_tentados": 0
}

round4_topuria = {
    "nround": 4,
    "golpes_acertados": 17,
    "golpes_tentados": 29,
    "cabeca_acertados": 12,
    "cabeca_tentados" : 22,
    "corpo_acertados": 4,
    "corpo_tentados": 6,
    "perna_acertados": 1,
    "perna_tentados": 1
}

round1_gaethje = {
    "nround": 1,
    "golpes_acertados": 32,
    "golpes_tentados": 68,
    "cabeca_acertados": 30,
    "cabeca_tentados" : 65,
    "corpo_acertados": 2,
    "corpo_tentados": 2,
    "perna_acertados": 0,
    "perna_tentados": 1
}

round2_gaethje = {
    "nround": 2,
    "golpes_acertados": 12,
    "golpes_tentados": 35,
    "cabeca_acertados": 11,
    "cabeca_tentados" : 32,
    "corpo_acertados": 1,
    "corpo_tentados": 3,
    "perna_acertados": 0,
    "perna_tentados": 0
}

round3_gaethje = {
    "nround": 3,
    "golpes_acertados": 22,
    "golpes_tentados": 36,
    "cabeca_acertados": 19,
    "cabeca_tentados" : 32,
    "corpo_acertados": 2,
    "corpo_tentados": 3,
    "perna_acertados": 1,
    "perna_tentados": 1
}

round4_gaethje = {
    "nround": 4,
    "golpes_acertados": 25,
    "golpes_tentados": 53,
    "cabeca_acertados": 19,
    "cabeca_tentados" : 46,
    "corpo_acertados": 3,
    "corpo_tentados": 4,
    "perna_acertados": 3,
    "perna_tentados": 3
}

rounds_topuria = [round1_topuria, round2_topuria, round3_topuria, round4_topuria]
rounds_gaethje = [round1_gaethje,round2_gaethje,round3_gaethje,round4_gaethje]

rounds = ["R1","R2","R3","R4"]
golpes_topuria = []
golpes_gaethje = []


for dados_round in rounds_topuria:
    golpes_topuria.append(dados_round["cabeca_acertados"])

for dados_round in rounds_gaethje:
    golpes_gaethje.append(dados_round["cabeca_acertados"])

numeros = [0,1,2,3]
largura = 0.4 

plt.bar([p - largura/2 for p in numeros], golpes_topuria, largura, label="Topuria")
plt.bar([p + largura/2 for p in numeros], golpes_gaethje, largura, label="Gaethje")

plt.xticks(numeros, rounds)
plt.legend()

plt.title("Golpes na cabeça: Topuria x Gaethje.")
plt.ylabel("Golpes Conectados")
plt.xlabel("Rounds")
plt.savefig("golpes_cabeca.png")
plt.show()

