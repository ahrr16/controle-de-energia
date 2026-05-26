# Organização dos dados referentes ao funcionamento da colônia 
energia = [100, 90, 80, 70, 60, 50, 40, 30, 20, 10] # Representa a porcentagem de energia inicial disponível 
consumo = [75, 65, 55, 45, 35, 25, 15,] # Representa a porcentagem de energia consumida em diferentes cenários
vento = [834, 751, 668, 584, 501, 417, 334, 250, 167, 84] # Representa a velocidade do vento em km/h, que influencia a geração de energia eólica
energia_gerada = [99.9, 87.9, 78.9, 68.7, 57.9, 48.9, 39.9, 29.9, 19.9, 9.9] # Representa a porcentagem de energia gerada com base na velocidade do vento, seguindo uma relação linear

# Tomada de decisões para otimização do consumo de energia
# A biblioteca 'random' serve para selecionar aleatoriamente um valor de consumo e energia para simular diferentes cenários
import random

e_utilizada = random.randint(0, len(energia) - 1) # Seleciona aleatoriamente um índice para acessar um valor de energia disponível
c_utilizado = random.randint(0, len(consumo) - 1) # Seleciona aleatoriamente um índice para acessar um valor de consumo, simulando diferentes cenários de demanda de energia
print(f"Consumo atual: {consumo[c_utilizado]}%", f'Energia atual: {energia[e_utilizada]}%' ) # Imprime o consumo e a energia disponíveis para o cenário atual

# Algoritmo de tomada de decisão para otimizar o consumo de energia com base na energia disponível e no consumo atual, 
# priorizando a manutenção do suporte de vida e a eficiência energética

if energia[e_utilizada] < 50:
    print("Diminuir consumo, priorizando suporte de vida!") 
elif consumo[c_utilizado] > energia[e_utilizada] or consumo[c_utilizado] > energia[e_utilizada] <= 50:
    print('Reduzir consumo')
elif consumo[c_utilizado] < energia[e_utilizada] >= 50:
    print("Manter consumo.")

# Regressão linear para previsão de geração elétrica
# A biblioteca 'sklearn' é utilizada para realizar a regressão linear, permitindo prever a geração de energia com base na velocidade do vento
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

X = np.array(vento).reshape(-1, 1) # A variável independente (velocidade do vento) é convertida em um array 2D para ser utilizada na regressão linear
y = np.array(energia_gerada).reshape(-1, 1) # A variável dependente (energia gerada) é convertida em um array 2D para ser utilizada na regressão linear 

modelo = LinearRegression() # Cria uma instância do modelo de regressão linear

modelo.fit(X, y) # Ajusta o modelo de regressão linear aos dados, encontrando os coeficientes que melhor descrevem a relação entre a velocidade do vento e a energia gerada

print("Intercepto (β₀):", modelo.intercept_)
print("Inclinação (β₁):", modelo.coef_[0])

y_pred = modelo.predict(X) # Gera as previsões de energia gerada com base no modelo ajustado, utilizando os valores de velocidade do vento como entrada

# Avaliação do modelo de regressão linear
plt.figure('Vento vs Energia Gerada')
plt.scatter(X, y, color='blue', label='Observado')
plt.plot(X, y_pred, color='red', label='Ajuste Linear')
plt.xlabel('Vento (km/h)')
plt.ylabel('Energia (%)')
plt.legend()
plt.show()

# Prever valores de energia gerada para novos valores de vento
# A biblioteca 'random' serve para selecionar aleatoriamente novos valores de vento para simular diferentes cenários

novos_ventos = np.array([100, 200, 300, 400, 500]).reshape(-1, 1) # Define novos valores de velocidade do vento para os quais queremos prever a energia gerada, convertendo-os em um array 2D para ser utilizado na regressão linear
v_utilizado = random.randint(0, len(novos_ventos) - 1) # Seleciona aleatoriamente um índice para acessar um valor de vento, simulando diferentes cenários de previsão de energia gerada

previsoes = modelo.intercept_ + modelo.coef_[0]*novos_ventos[v_utilizado] # Calcula a previsão de energia gerada para o valor de vento selecionado, utilizando a fórmula da regressão linear
print(f"Previsões de energia gerada para {novos_ventos[v_utilizado]} km/h:{previsoes}%" ) # Imprime a previsão de energia gerada para o valor de vento selecionado

# Análise do uso da energia

e_g_utilizada = random.randint(0, len(energia_gerada) - 1) # Seleciona aleatoriamente um índice para acessar um valor de energia gerada, simulando diferentes cenários de análise do uso da energia

# Com base na energia gerada e no consumo atual, o algoritmo de tomada de decisão avalia se é necessário armazenar energia excedente para uso futuro ou utilizar energia armazenada para suprir a demanda, otimizando o uso dos recursos energéticos disponíveis e garantindo a sustentabilidade da colônia
if energia_gerada[e_g_utilizada] > consumo[c_utilizado]: 
    print("Armazenar energia excedente para uso futuro.")
elif energia_gerada[e_g_utilizada] < consumo[c_utilizado]:
    print("Utilizar energia armazenada para suprir a demanda.")
