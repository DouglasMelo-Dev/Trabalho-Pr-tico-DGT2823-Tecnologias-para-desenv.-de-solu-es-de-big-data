import pandas as pd

# ============================================================
# Trabalho Prático | DGT2823
# Tecnologias para desenvolvimento de soluções de Big Data
# Tema: Leitura, visualização e limpeza de dados com Pandas
# ============================================================

# ------------------------------------------------------------
# Microatividade 1
# Ler um arquivo CSV usando a biblioteca Pandas
# ------------------------------------------------------------

df = pd.read_csv(
    "dados.csv",
    sep=";",
    engine="python",
    encoding="utf-8"
)

print("\n================ MICROATIVIDADE 1 ================")
print("DataFrame original:")
print(df)


# ------------------------------------------------------------
# Microatividade 2
# Criar um subconjunto de dados com parte das colunas
# ------------------------------------------------------------

subconjunto = df[["Duration", "Pulse", "Calories"]]

print("\n================ MICROATIVIDADE 2 ================")
print("Subconjunto com as colunas Duration, Pulse e Calories:")
print(subconjunto)


# ------------------------------------------------------------
# Microatividade 3
# Configurar o número máximo de linhas exibidas
# ------------------------------------------------------------

pd.set_option("display.max_rows", 9999)

print("\n================ MICROATIVIDADE 3 ================")
print("DataFrame original usando to_string():")
print(df.to_string())


# ------------------------------------------------------------
# Microatividade 4
# Exibir as primeiras e últimas N linhas do conjunto de dados
# ------------------------------------------------------------

print("\n================ MICROATIVIDADE 4 ================")
print("Primeiras 10 linhas:")
print(df.head(10))

print("\nÚltimas 10 linhas:")
print(df.tail(10))


# ------------------------------------------------------------
# Microatividade 5
# Exibir informações gerais sobre o conjunto de dados
# ------------------------------------------------------------

print("\n================ MICROATIVIDADE 5 ================")
print("Informações gerais do DataFrame:")
df.info()

print("\nTotal de linhas:", df.shape[0])
print("Total de colunas:", df.shape[1])
print("\nQuantidade de valores nulos por coluna:")
print(df.isnull().sum())

print("\nTipos de dados de cada coluna:")
print(df.dtypes)

print("\nMemória utilizada pelo DataFrame:")
print(df.memory_usage(deep=True))


# ============================================================
# Trabalho Prático
# Limpeza e transformação do conjunto de dados
# ============================================================

print("\n================ TRABALHO PRÁTICO ================")

# Criando uma cópia do conjunto de dados original
df_limpo = df.copy()

print("\nCópia do DataFrame original criada:")
print(df_limpo)


# ------------------------------------------------------------
# 1. Substituir valores nulos da coluna Calories por 0
# ------------------------------------------------------------

df_limpo["Calories"] = df_limpo["Calories"].fillna(0)

print("\nApós substituir valores nulos de Calories por 0:")
print(df_limpo.to_string())


# ------------------------------------------------------------
# 2. Substituir valores nulos da coluna Date por '1900/01/01'
# ------------------------------------------------------------

df_limpo["Date"] = df_limpo["Date"].fillna("1900/01/01")

print("\nApós substituir valores nulos de Date por '1900/01/01':")
print(df_limpo.to_string())


# ------------------------------------------------------------
# Observação:
# O roteiro informa que a conversão direta para datetime pode gerar erro,
# pois existem datas em formatos diferentes:
# - '1900/01/01'
# - 20201226
#
# Para corrigir, primeiro substituímos '1900/01/01' por NaN.
# Depois, tratamos especificamente o valor 20201226.
# ------------------------------------------------------------

df_limpo["Date"] = df_limpo["Date"].replace("1900/01/01", pd.NA)

print("\nApós substituir '1900/01/01' por NaN:")
print(df_limpo.to_string())


# ------------------------------------------------------------
# 3. Corrigir especificamente o valor 20201226
# ------------------------------------------------------------

df_limpo["Date"] = df_limpo["Date"].replace(
    "20201226",
    pd.to_datetime("20201226", format="%Y%m%d")
)

print("\nApós corrigir especificamente o valor 20201226:")
print(df_limpo.to_string())


# ------------------------------------------------------------
# 4. Converter toda a coluna Date para datetime
# ------------------------------------------------------------

df_limpo["Date"] = pd.to_datetime(
    df_limpo["Date"],
    errors="coerce"
)

print("\nApós converter toda a coluna Date para datetime:")
print(df_limpo.to_string())


# ------------------------------------------------------------
# 5. Remover registros com valores nulos na coluna Date
# ------------------------------------------------------------

df_limpo = df_limpo.dropna(subset=["Date"])

print("\nApós remover registros com Date nulo:")
print(df_limpo.to_string())


# ------------------------------------------------------------
# 6. Conferência final
# ------------------------------------------------------------

print("\nInformações finais do DataFrame tratado:")
df_limpo.info()

print("\nValores nulos restantes por coluna:")
print(df_limpo.isnull().sum())

print("\nDataFrame final tratado:")
print(df_limpo.to_string())
