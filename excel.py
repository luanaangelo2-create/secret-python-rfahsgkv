import openpyxl as openpyxl
import numpy as np

# Metodo para gerar as tabelas


def montarTabela(df, identificacao):

    resultado: any
    if identificacao == "gargalo":
        resultado = montarTabelaGargalo(df)
    else:
        resultado = montarTabelaEficiencia(df)

    return resultado

# Montar Tabela de Gargalo


def montarTabelaGargalo(dadosGargalo):
    dadosGargalo["Metrica_Gargalo"] = np.where(
        dadosGargalo["Gargalo"] < 1, "Atrasado", "No prazo"
    )

    return dadosGargalo


# Montar Tabela de Eficiencia


def montarTabelaEficiencia(dadosEficiencia):
    # 1. Lista de condições
    condicoes = [
        dadosEficiencia["Eficiencia"] > 1,
        dadosEficiencia["Eficiencia"] == 1,
        dadosEficiencia["Eficiencia"] < 1,
    ]

    # 2. Lista de resultados correspondentes
    resultados = ["Eficiente", "No limite", "Atrasado"]

    # 3. Aplicação da lógica (com um valor padrão caso nenhum seja atendido)
    dadosEficiencia["Metrica_Eficiencia"] = np.select(
        condicoes, resultados, default="Indefinido"
    )

    return dadosEficiencia
