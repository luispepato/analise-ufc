# Topuria x Gaethje: o que aconteceu?

## Pergunta
O que fez diferença na luta entre Ilia Topuria e Justin Gaethje, no UFC Freedom 250 (14/06/2026)? Como um favorito tão grande saiu derrotado?

## Dados
Golpes significativos por round (total, cabeça, corpo e perna), retirados do UFCStats.

## Resultado

| Golpes acertados | Topuria | Gaethje |
|---|---|---|
| Total | 97 | 91 |
| Cabeça | 55 | 79 |
| Corpo | 37 | 8 |
| Perna | 5 | 4 |

![Golpes na cabeça por round, Topuria x Gaethje](golpes_cabeca.png)

- Topuria acertou mais no total, mas Gaethje acertou 24 golpes a mais na cabeça.
- Gaethje acertou mais na cabeça nos rounds 1, 3 e 4.
- No 2º round, 24 dos 44 golpes de Topuria foram no corpo.
- Nos rounds 3 e 4, Gaethje venceu no total de golpes por 47 a 24.

A luta terminou em nocaute técnico, com o córner de Topuria parando o combate após o 4º round.

> **Principal achado:** Topuria acertou mais golpes no total (97 a 91), mas Gaethje acertou muito mais na cabeça (79 a 55).

## Hipótese e limites
Minha hipótese é que o dano acumulado na cabeça, somado ao desgaste de Topuria depois de um 2º round intenso, decidiu a luta.

Os dados não comprovam isso:
- é a análise de uma única luta;
- quantidade de golpes não mede a força nem o dano de cada um;
- não analisei knockdowns, quedas nem tempo de controle.

## Como rodar
Com Python 3.12 ou superior:

```
python -m pip install matplotlib
python analise.py
python grafico.py
```