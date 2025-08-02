import pandas as pd

def carregar_dados(arquivo):
    try:
        df = pd.read_csv(arquivo)
        return df
    except Exception as e:
        raise ValueError(f"Erro ao carregar o arquivo: {e}")

def tratar_dados(df):
    df.columns = [col.strip().capitalize() for col in df.columns]
    df = df.rename(columns={"Data": "Data", "Descrição": "Descricao", "Valor": "Valor", "Categoria": "Categoria"})

    # Conversão de tipos
    df["Data"] = pd.to_datetime(df["Data"], errors='coerce').dt.strftime("%d/%m/%Y")
    df["Valor"] = pd.to_numeric(df["Valor"], errors='coerce')

    # Limpeza de valores inválidos
    df = df.dropna(subset=["Data", "Valor", "Categoria"])
    df = df.sort_values("Data")

    df = df.reset_index(drop=True)
    df.index = df.index + 1
    return df