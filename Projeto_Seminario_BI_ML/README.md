# Seminário: Integração de Machine Learning com Power BI (Previsão de Vendas)

Este projeto demonstra uma solução completa de Business Intelligence (BI) e Machine Learning (ML), integrando um modelo preditivo (Regressão Linear) diretamente a um painel do Power BI. O objetivo é prever o volume de vendas com base no investimento em publicidade.

**Curso:** Análise e Desenvolvimento de Sistemas
**Disciplina:** [Nome da Disciplina]
**Professor:** [Nome do Professor]
**Autor:** [Seu Nome Completo]
**Data:** 28/10/2025

---

## 🚀 Arquitetura da Solução

Este projeto utiliza uma arquitetura de MLOps (Operações de Machine Learning) que separa o **Treinamento** (processo pesado, feito offline) da **Inferência** (processo leve, feito sob demanda pelo Power BI).

Isto garante que o painel do Power BI seja rápido e responsivo, pois ele não precisa retreinar o modelo a cada atualização; ele apenas *usa* o modelo que já está pronto.

O fluxo de trabalho é dividido em duas etapas:

1.  **Fase 1: Treinamento (Offline)**
    * O script `treinar_modelo.py` é executado manualmente (ou de forma agendada).
    * Ele usa os dados históricos de `dados_vendas.csv`.
    * Ele treina um modelo de Regressão Linear usando `scikit-learn`.
    * O modelo treinado (o "cérebro") é salvo no arquivo `modelo_vendas.pkl` usando `joblib`.

2.  **Fase 2: Inferência (Power BI)**
    * O Power BI é aberto pelo usuário.
    * Ele usa o conector "Script do Python" para executar o `script_powerbi.py`.
    * Este script leve **carrega** o `modelo_vendas.pkl` já treinado.
    * Ele carrega os mesmos dados de vendas (ou dados novos) para fazer as previsões.
    * Ele gera um DataFrame final contendo as vendas reais e as `Vendas_Previstas`.
    * Este DataFrame é carregado no modelo de dados do Power BI para a criação dos visuais.

![Arquitetura](https://i.imgur.com/v8H4m1q.png)
*(Você pode usar este link de diagrama ou criar o seu no todiagram.com)*

---

## 🛠️ Como Executar

Siga estes passos para replicar o projeto.

### Pré-requisitos

* Python 3.8+
* Power BI Desktop
* As bibliotecas Python listadas no arquivo `requirements.txt`.

Para instalar as dependências, execute no seu terminal:
```bash
pip install -r requirements.txt