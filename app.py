import streamlit as st
import pandas as pd
from utils import carregar_dados, tratar_dados
from visuals import graficos_resumo

st.set_page_config(page_title="Controle de Gastos - Acompanhamento Financeiro", layout="wide")
st.title("Painel Financeiro Pessoal")

st.sidebar.header("📤 Upload da Planilha")
arquivo = st.sidebar.file_uploader("Envie seu arquivo .csv com as colunas: Data, Descrição, Valor, Categoria", type=["csv"])

if arquivo:
    df = carregar_dados(arquivo)
    df_tratado = tratar_dados(df)
    categorias = df_tratado["Categoria"].unique()
    categoria_filtro = st.sidebar.multiselect("Filtrar por Categoria", categorias, default=categorias)
    df_filtrado = df_tratado[df_tratado["Categoria"].isin(categoria_filtro)]

    st.subheader("📋 Tabela de Gastos")
    df_exibir = df_filtrado.copy()
    df_exibir["Valor"] = df_exibir["Valor"].apply(lambda x: f"R$ {x:,.2f}".replace(",", "v").replace(".", ",").replace("v", "."))

    st.dataframe(df_exibir, use_container_width=True)


    st.markdown("---")
    graficos_resumo(df_tratado)
else:
    st.info("Faça upload de uma planilha .csv para começar a visualizar seus dados.")
