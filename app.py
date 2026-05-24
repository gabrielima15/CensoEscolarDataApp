import pandas as pd


matricula = pd.read_csv("tabela_dados/microdados_censo_escolar/dados/Tabela_Matricula_2025.csv",
sep=";",encoding="latin1")

escolar = pd.read_csv("tabela_dados/microdados_censo_escolar/dados/Tabela_Escola_2025.csv",
sep=";",encoding="latin1")


matricula_filtro = matricula[
    [
        "CO_ENTIDADE",
        "QT_MAT_BAS",
        "QT_MAT_INF",
        "QT_MAT_FUND",
        "QT_MAT_MED",
        "QT_MAT_PROF_D",
        "QT_MAT_EJA_D",
        "QT_MAT_ESP_D",
    ]
]

escolar_filtrado = escolar[
    [
        "NU_ANO_CENSO",
        "NO_REGIAO",
        "CO_REGIAO",
        "NO_UF",
        "SG_UF",
        "CO_UF",
        "NO_MUNICIPIO",
        "CO_MUNICIPIO",
        "NO_MESORREGIAO",
        "CO_MESORREGIAO",
        "NO_MICRORREGIAO",
        "CO_MICRORREGIAO",
        "NO_ENTIDADE",
        "CO_ENTIDADE"
    ]
]

matricula_escolar = escolar_filtrado.merge(matricula_filtro,on="CO_ENTIDADE")

pb = matricula_escolar[matricula_escolar["CO_UF"] == 25]

ranckeando_tabela = pb.sort_values(by="QT_MAT_BAS",ascending=False)

class30 = ranckeando_tabela.head(30)

salvar_json = class30.to_json()

class30.to_json("top30_paraiba.json", orient='records', indent=4,force_ascii=False)
print("Arquivo top30_paraiba.json gerado com sucesso!")
