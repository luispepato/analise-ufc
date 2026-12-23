# Golpes significativos por round. Fonte: UFCStats.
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
rounds_gaethje = [round1_gaethje, round2_gaethje, round3_gaethje, round4_gaethje]

def precisao (acertados, tentados):
    return acertados / tentados * 100

print("Informações dos rounds de Ilia Topuria x Justin Gaethje: \n")

def informacoes_lutadores(informacoes1,informacoes2):

    acertados_total_topuria = 0
    acertados_total_gaethje = 0

    cabeca_total_topuria = 0
    cabeca_total_gaethje = 0

    corpo_total_topuria = 0
    corpo_total_gaethje = 0

    for a,b in zip (informacoes1,informacoes2):
        
        precisao_topuria = precisao(a["golpes_acertados"],a["golpes_tentados"])
        precisao_gaethje = precisao(b["golpes_acertados"],b["golpes_tentados"])

        print("ILIA TOPURIA (EL MATADOR):")
        print(f"Round: {a["nround"]}, Golpes Acertados: {a["golpes_acertados"]}, Golpes Aplicados: {a["golpes_tentados"]}, Precisão: {precisao_topuria:.1f}%, Golpes na cabeça conectados do round: {a["cabeca_acertados"]}, Golpes no corpo conectados do round: {a["corpo_acertados"]}.\n")

        print("JUSTIN GAETHJE:")
        print(f"Round: {b["nround"]}, Golpes Acertados: {b["golpes_acertados"]}, Golpes Aplicados: {b["golpes_tentados"]}, Precisão: {precisao_gaethje:.1f}% , Golpes na cabeça conectados do round: {b["cabeca_acertados"]}, Golpes no corpo conectados do round: {b["corpo_acertados"]}.\n")

        diferenca = a["golpes_acertados"] - b["golpes_acertados"]
        
        if a["golpes_acertados"] > b["golpes_acertados"]:
            print(f"Ilia Topuria, por {diferenca}.\n")
        elif b["golpes_acertados"] > a["golpes_acertados"]:
            diferenca = abs(diferenca)
            print(f"Justin Gaethje, por {diferenca}\n")
        else:
            print("Empate.\n")

        acertados_total_topuria += a["golpes_acertados"]
        acertados_total_gaethje += b["golpes_acertados"]

        cabeca_total_topuria += a["cabeca_acertados"]
        cabeca_total_gaethje += b["cabeca_acertados"]

        corpo_total_topuria += a["corpo_acertados"]
        corpo_total_gaethje += b["corpo_acertados"]

    return acertados_total_topuria, acertados_total_gaethje, cabeca_total_topuria, cabeca_total_gaethje, corpo_total_topuria, corpo_total_gaethje


acertados_total_topuria, acertados_total_gaethje, cabeca_total_topuria, cabeca_total_gaethje, corpo_total_topuria, corpo_total_gaethje = informacoes_lutadores(rounds_topuria, rounds_gaethje)

print(f"Totais de golpes certos de Ilia Topuria na luta: {acertados_total_topuria}.")
print(f"Totais de golpes certos de Justin Gaethje na luta: {acertados_total_gaethje}.\n")

print(f"Totais de golpes certos de Ilia Topuria na cabeça na luta: {cabeca_total_topuria}.")
print(f"Totais de golpes certos de Justin Gaethje na cabeça na luta: {cabeca_total_gaethje}.\n")

print(f"Totais de golpes certos de Ilia Topuria no corpo na luta: {corpo_total_topuria}.")
print(f"Totais de golpes certos de Justin Gaethje no corpo na luta: {corpo_total_gaethje}.\n")

# Dados: Topuria dominou o R2, mas perdeu volume; Gaethje venceu R3 e R4 (47 a 24).
# Hipótese: desgaste do Topuria após buscar o nocaute no R2 (a investigar).