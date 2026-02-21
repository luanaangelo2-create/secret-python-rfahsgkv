import pandas as pd
import os
import excel


# LimpaTela
def limpar_tela():
    # os.name == 'nt' significa que o sistema é Windows
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")


# Coleta o nome
nome = input("Me diga seu nome: \n")
print(f"\nÉ um prazer te conhecer, {nome}!")

# Apresentação
print("Vou te explicar um pouco como vamos trabalhar:\n")
print("Nossa missão é transformar dados em decisão.\n")
print(
    "Responda as perguntas abaixo e vamos construir juntos um tratamento de base de dados.\n"
)

# Limpar Tela
input("Pressione Enter para continuar...")
limpar_tela()

# Introdução
print("----\n")
print(
    "Você recebeu uma base operacional crua e precisa tomar algumas decisões do que vai mostrar no painel executivo final.\n"
)
print(
    "Com base em suas respostas, gerarei um arquivo em excel para apoiar a construção dos seus gráficos.\n"
)
print("----\n")

# Código da base com inconsistências
dados = {
    "ID": [101, 101, 102, 103, 104, 105, 106, 107],
    "Data": [
        "01/01/2026",
        "01-01-26",
        "2026/01/03",
        "05/01/26",
        "07-01-2026",
        "2026/01/08",
        "09/01/26",
        "2026-01-10",
    ],
    "Equipe": ["A", "A", "B", "A", "C", "B", "C", "A"],
    "Tipo_Demanda": [
        "Incidente",
        "Incidente",
        "Projeto",
        "Incidente",
        "Melhoria",
        "Projeto",
        "Melhoria",
        "Incidente",
    ],
    "Status": [
        "Concluido",
        "Concluído",
        "Em aberto",
        "Finalizado",
        "Aberto",
        "concluído",
        "Finalizado",
        "Em Aberto",
    ],
    "SLA": [2, 2, 3, 2, 4, 3, 4, 2],
    "Tempo_Real": [3, 3, 2, 1, 5, 4, 3, 2],
    "Custo": [500, 500, 300, 200, 800, 350, 600, 250],
}

df = pd.DataFrame(dados)

# Mapeamento de status
mapa_status = {
    "Concluido": "Concluído",
    "concluído": "Concluído",
    "Finalizado": "Concluído",
    "Em Aberto": "Aberto",
    "Em aberto": "Aberto",
}

# Validação1 - Sim ou Não
resposta = input("Você deseja ver a base? (Sim/Não): \n").strip().lower()
if resposta == "sim" or resposta == "s":
    print("------------------------------------------------------------------------")
    print("Preparando a base de dados para você...")
    print("------------------------------------------------------------------------")

    # Código para mostrar a base
    print("\n Base operacional recebida:\n")
    print(df)

    # Diagnóstico Base inconsistente
    print("------------------------------------------------------------------------")
    print("\n Diagnóstico inicial da base:")
    print("------------------------------------------------------------------------")

    print(f"\n Total de registros: {len(df)}")
    duplicados = df.duplicated(subset=["ID"]).sum()
    print(f"\n Registros duplicados identificados: {duplicados}")
    formatos_data = df["Data"].apply(lambda x: type(x)).nunique()
    print("\n Datas possuem formatos inconsistentes.")
    status_unicos = df["Status"].nunique()
    print(f"\n Status diferentes encontrados: {status_unicos}")

elif resposta == "não" or resposta == "nao" or resposta == "n":
    print("Tudo bem! Vamos prosseguir.")
else:
    print("Resposta inválida. Por favor, digite Sim ou Não.")

# Limpar Tela
input("\n Pressione Enter para continuar...")
limpar_tela()

# Perguntas
print("------------------------------------------------------------------------")
print("\n Vamos as perguntas: \n")
print("------------------------------------------------------------------------")

# Pergunta1
prioridade1 = None
resposta1Certa = False

while not resposta1Certa:
    resposta1 = (
        input("Nesse projeto, você deseja priorizar Prazo ou Custo? \n").strip().lower()
    )

    if resposta1 == "prazo":
        prioridade1 = "prazo"
        print(
            "------------------------------------------------------------------------"
        )
        print("\n Você respondeu Prazo.\n")
        print(
            "------------------------------------------------------------------------"
        )
        print("\n Identifiquei que os dados de datas estão despadronizados, vamos corrigir:\n")
        df["Data"] = pd.to_datetime(df["Data"], format="mixed", dayfirst=True)
        print(df)
        print(f"\nTotal de registros após tratamento: {len(df)}")
        resposta1Certa = True
    elif resposta1 == "custo":
        prioridade1 = "custo"
        print(
            "------------------------------------------------------------------------"
        )
        print("\n Você respondeu custo.\n")
        print(
            "------------------------------------------------------------------------"
        )
        print(
            "\n Percebi que os dados de custo estão bem estruturados, vamos prosseguir.\n"
        )
        resposta1Certa = True
    else:
        print("Resposta inválida. Por favor, digite Prazo ou Custo.")

# **** USAR DEPOIS *****
# if prioridade:
#    print(f'\nLembrando: Em prioridade, você respondeu {prioridade1},.')

# Limpar Tela
input("\n Pressione Enter para continuar...")
limpar_tela()

# Pergunta2
recorte = None
resposta2Certa = False

while not resposta2Certa:
    print(
        "\n Qual recorte você gostaria de analisar? Por equipe ou Por tipo de demanda?\n"
    )
    resposta2 = input("** Atenção: Responda Equipe ou Demanda: \n").strip().lower()

    if resposta2 == "demanda":
        recorte = "demanda"
        print(
            "------------------------------------------------------------------------"
        )
        print("\n Você respondeu Demanda.\n")
        print(
            "------------------------------------------------------------------------"
        )
        print(
            "\n Identifiquei que existem dados duplicados e despadronizados, vamos corrigir:\n"
        )
        df = df.drop_duplicates(subset=["ID"])
        df["Data"] = pd.to_datetime(df["Data"], format="mixed", dayfirst=True)
        df["Status"] = df["Status"].replace(mapa_status)
        print(df)
        print(
            "------------------------------------------------------------------------"
        )
        print("\n Dados estruturados com sucesso! \n")
        print(
            "------------------------------------------------------------------------"
        )
        resposta2Certa = True
    elif resposta2 == "equipe":
        recorte = "equipe"
        print(
            "------------------------------------------------------------------------"
        )
        print("\n Você respondeu Equipe.\n")
        print(
            "------------------------------------------------------------------------"
        )
        print(
            "\n Percebi que os dados de equipe estão bem estruturados, vamos prosseguir.\n"
        )
        resposta2Certa = True
    else:
        print("Resposta inválida. Por favor, digite Equipe ou Demanda.")

# **** USAR DEPOIS *****
# if recorte:
#    print(f'\nLembrando: Na segunda questão, você respondeu {recorte}.')

# Limpar Tela
input("\n Pressione Enter para continuar...")
limpar_tela()

# Pergunta3
identificacao = None
resposta3Certa = False

while not resposta3Certa:
    print("\n Nesse projeto, você prefere Identificar gargalos ou Medir Eficiência?\n")
    resposta3 = (
        input("\n** Atenção: Responda Gargalo ou Eficiência: \n")
        .strip()
        .lower()
        .replace("ê", "e")
    )

    if resposta3 == "gargalo":
        identificacao = "gargalo"
        print(
            "------------------------------------------------------------------------"
        )
        print("\n Você respondeu Identificar Gargalos.\n")
        print(
            "------------------------------------------------------------------------"
        )
        print(
            "\n Notei que é necessário criar uma coluna para o calculo de gargalos, vamos corrigir:\n"
        )
        df["Gargalo"] = df["Tempo_Real"] - df["SLA"]
        print(df)
        print(
            "------------------------------------------------------------------------"
        )
        print("\n Coluna criada com sucesso! \n")
        print(
            "------------------------------------------------------------------------"
        )
        print("\n Vou aproveitar e padronizar os demais dados de colunas:\n")
        df = df.drop_duplicates(subset=["ID"])
        df["Data"] = pd.to_datetime(df["Data"], format="mixed", dayfirst=True)
        df["Status"] = df["Status"].replace(mapa_status)
        print(df)
        resposta3Certa = True
    elif resposta3 == "eficiencia":
        identificacao = "eficiencia"
        print(
            "------------------------------------------------------------------------"
        )
        print("\n Você respondeu Medir Eficiência.\n")
        print(
            "------------------------------------------------------------------------"
        )
        print(
            "\n Notei que é necessário criar uma coluna para o calculo de eficiência, vamos corrigir:\n"
        )
        df["Eficiencia"] = df["SLA"] / df["Tempo_Real"]
        print(df)
        print(
            "------------------------------------------------------------------------"
        )
        print("\n Coluna criada com sucesso! \n")
        print(
            "------------------------------------------------------------------------"
        )
        print("\n Vou aproveitar e padronizar os demais dados de colunas:\n")
        df = df.drop_duplicates(subset=["ID"])
        df["Data"] = pd.to_datetime(df["Data"], format="mixed", dayfirst=True)
        df["Status"] = df["Status"].replace(mapa_status)
        print(df)
        resposta3Certa = True
    else:
        print("Resposta inválida. Por favor, digite Equipe ou Demanda.")

# **** USAR DEPOIS *****
# if identificacao:
#    print(f'\nLembrando: Na Terceira questão, você respondeu {identificacao}.')

# Limpar Tela
input("\n Pressione Enter para continuar...")
limpar_tela()

# BLOCO FINAL
print("------------------------------------------------------------------------")
print("\n VAMOS RELEMBRAR SUAS RESPOSTAS?\n")
print("------------------------------------------------------------------------")

# Resposta1
if prioridade1:
    print(f"\nLembrando: Em prioridade, você respondeu {prioridade1}.")

# Resposta2
if recorte:
    print(f"\nLembrando: Na segunda questão, você respondeu {recorte}.")

# Resposta3
if identificacao:
    print(f"\nLembrando: Na Terceira questão, você respondeu {identificacao}.")

# ConviteExcel
print("\nVamos ver como ficou o arquivo em excel já tratado?\n ")


tabelaFinal = excel.montarTabela(df, identificacao)

#Gerar Excel
tabelaFinal.to_excel('Projetosite.xlsx', index=False)
print("Arquivo Excel gerado com sucesso! Consulte sua área de download.")


input()