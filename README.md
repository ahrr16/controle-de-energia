# 🌬️ Sistema de Gestão Energética para Colônia

## 📌 Descrição

Este projeto simula a **gestão de energia de uma colônia**, considerando:

- Energia disponível
- Consumo energético
- Geração de energia baseada na velocidade do vento

O sistema utiliza:
- Simulação aleatória de cenários
- Algoritmos de decisão
- Regressão linear para previsão de energia

---

## ⚙️ Funcionalidades

### 🔋 1. Organização dos Dados

- `energia`: porcentagem de energia disponível  
- `consumo`: níveis de consumo  
- `vento`: velocidade do vento (km/h)  
- `energia_gerada`: energia produzida com base no vento  

---

### 🎲 2. Simulação de Cenários

O sistema utiliza `random` para gerar cenários aleatórios:

- Seleciona consumo e energia disponíveis
- Simula diferentes situações de uso energético

---

### 🧠 3. Tomada de Decisão

Regras aplicadas:

- Se energia < 50%  
  → reduzir consumo e priorizar suporte de vida  

- Se consumo > energia  
  → reduzir consumo  

- Caso contrário  
  → manter consumo  

---

### 📈 4. Regressão Linear

Utiliza `scikit-learn` para prever energia com base no vento.

Etapas:
1. Preparação dos dados (`reshape`)
2. Treinamento do modelo
3. Obtenção dos coeficientes
4. Geração de previsões

---

### 📊 5. Visualização

Gera um gráfico com:

- Pontos observados
- Linha de regressão

---

### 🔮 6. Previsão de Energia

Calcula previsões com base na fórmula:
