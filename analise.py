# Golpes significativos por round. Fonte: UFCStats.

informacoes_topuria =[(1,29,58),(2,44,60),(3,7,15),(4,17,29)]
informacoes_gaethje =[(1,32,68),(2,12,35),(3,22,36),(4,25,53)]

def precisao (acertados, tentados):
    return acertados / tentados * 100

print("Informações dos rounds de Ilia Topuria x Justin Gaethje: \n")

def informacoes_lutadores(informacoes1,informacoes2):

    acertados_total_topuria = 0
    acertados_total_gaethje = 0

    for a,b in zip (informacoes1,informacoes2):
        
        precisao_topuria = precisao(a[1],a[2])
        precisao_gaethje = precisao(b[1],b[2])

        print("ILIA TOPURIA (EL MATADOR):")
        print(f"Round: {a[0]}, Golpes Acertados: {a[1]}, Golpes Aplicados: {a[2]}, Precisão: {precisao_topuria:.1f}%\n")

        print("JUSTIN GAETHJE:")
        print(f"Round: {b[0]}, Golpes Acertados: {b[1]}, Golpes Aplicados: {b[2]}, Precisão: {precisao_gaethje:.1f}%\n")

        diferenca = a[1] - b[1]
        
        if a[1] > b[1]:
            print(f"Ilia Topuria, por {diferenca}.\n")
        elif b[1] > a[1]:
            diferenca = abs(diferenca)
            print(f"Justin Gaethje, por {diferenca}\n")
        else:
            print("Empate.\n")

        acertados_total_topuria += a[1]
        acertados_total_gaethje += b[1]

    return acertados_total_topuria, acertados_total_gaethje


acertados_total_topuria, acertados_total_gaethje = informacoes_lutadores(informacoes_topuria,informacoes_gaethje)

print(f"Totais de golpes certos de Ilia Topuria na luta: {acertados_total_topuria}.\n")
print(f"Totais de golpes certos de Justin Gaethje na luta: {acertados_total_gaethje}.\n")

# Dados: Topuria dominou o R2, mas perdeu volume; Gaethje venceu R3 e R4 (47 a 24).
# Hipótese: desgaste do Topuria após buscar o nocaute no R2 (a investigar).