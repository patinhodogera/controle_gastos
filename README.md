# README.md

Painel Financeiro Pessoal 💰

Aplicação interativa feita em Streamlit para ajudar usuários a visualizar e analisar seus gastos de forma prática e intuitiva.

## 📷 Demonstração

### 📊 Dashboard Principal
![Dashboard](images/dashboard.png)

## 💰 Tabela Financeira
![Tabela](images/tabela.png)

### 📈 Gráficos Dinâmicos
![Gráficos](images/graficos.png)
![Gráficos](images/graficos2.png)

## Funcionalidades

- Upload de planilhas CSV com dados financeiros
- Limpeza e tratamento automático dos dados
- Dashboard com:
  - Gastos por categoria (pizza)
  - Evolução mensal de gastos (linha)
  - Top 10 maiores gastos (barra)

## Como usar

1. Clone o repositório:
```bash
git clone https://github.com/patinhodogera/controle_gastos.git
cd controle_gastos
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

3. Rode a aplicação:
```bash
streamlit run app.py
```

4. Faça upload de uma planilha com as colunas:
`Data, Descrição, Valor, Categoria`

## Exemplo de planilha (`exemplo.csv`)
```
Data,Descrição,Valor,Categoria
2024-01-01,Supermercado,200,Alimentação
2024-01-05,Gasolina,150,Transporte
2024-01-10,Cinema,50,Lazer
```

---

### Requisitos
- Python 3.8+
- Streamlit
- Pandas
- Plotly
- Seaborn