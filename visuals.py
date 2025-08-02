import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px

def graficos_resumo(df):
    df["Data"] = pd.to_datetime(df["Data"], format="%d/%m/%Y")
    st.subheader("📊 Gastos por Categoria")
    categoria_sum = df.groupby("Categoria")["Valor"].sum().sort_values(ascending=False)
    fig1 = px.pie(values=categoria_sum.values, names=categoria_sum.index, title="Distribuição de Gastos por Categoria")
    st.plotly_chart(fig1, use_container_width=True)

    st.subheader("📈 Evolução dos Gastos Mensais")
    df["AnoMes"] = df["Data"].dt.to_period("M").astype(str)
    mensal = df.groupby("AnoMes")["Valor"].sum().reset_index()
    fig2 = px.line(mensal, x="AnoMes", y="Valor", markers=True, title="Gastos por Mês")
    st.plotly_chart(fig2, use_container_width=True)

    st.subheader("💸 Top 10 Maiores Gastos")
    top10 = df.sort_values("Valor", ascending=False).head(10)
    fig3 = px.bar(top10, x="Descricao", y="Valor", title="Top 10 Gastos Individuais", text_auto=True)
    st.plotly_chart(fig3, use_container_width=True)