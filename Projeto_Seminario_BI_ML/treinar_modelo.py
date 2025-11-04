import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib # Usado para salvar o modelo

# 1. Carregar os dados
df = pd.read_csv("dados_vendas.csv")

# 2. Separar os dados para o modelo
X = df[['Investimento_Ad']] # O que usamos para prever (Features)
y = df['Vendas']             # O que queremos prever (Target)

# 3. Criar e Treinar o modelo
# Usando Regressão Linear, o modelo mais simples
modelo = LinearRegression()
modelo.fit(X, y)

# 4. SALVAR O MODELO
# Esta é a parte mais importante. 
# Estamos salvando o modelo treinado em um arquivo.
joblib.dump(modelo, "modelo_vendas.pkl")

print("Modelo 'modelo_vendas.pkl' salvo com sucesso!")