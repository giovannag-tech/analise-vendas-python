# 📊 Análise de Vendas com Python e Pandas

## Objetivo

Este projeto realiza uma análise exploratória de dados de vendas utilizando Python e Pandas. A aplicação lê um arquivo CSV, calcula indicadores de desempenho e gera gráficos automaticamente para facilitar a interpretação dos resultados.

## Tecnologias Utilizadas

- Python
- Pandas
- Matplotlib
- CSV

## Estrutura do Projeto

```
analise-vendas-python/
│
├── dados/
│   └── vendas.csv
│
├── imagens/
│   ├── faturamento_produto.png
│   ├── faturamento_cidade.png
│   └── faturamento_categoria.png
│
├── src/
│   └── analise.py
│
├── requirements.txt
└── README.md
```

## Como executar

1. Clone este repositório.

2. Instale as dependências:

```bash
pip install -r requirements.txt
```

3. Execute o projeto:

```bash
python src/analise.py
```

## Funcionalidades

- Leitura de dados em CSV utilizando Pandas.
- Cálculo do faturamento por produto.
- Cálculo do faturamento por cidade.
- Cálculo do faturamento por categoria.
- Geração automática de gráficos.
- Exportação dos gráficos em formato PNG.

## Dashboard

### Faturamento por Produto

![Produto](imagens/faturamento_produto.png)

### Faturamento por Cidade

![Cidade](imagens/faturamento_cidade.png)

### Participação por Categoria

![Categoria](imagens/faturamento_categoria.png)

## Principais Insights

- São Paulo concentra o maior faturamento entre as cidades analisadas.
- A categoria Informática apresenta o maior faturamento.
- O Notebook foi o produto com maior faturamento.
- A geração automática de gráficos facilita a análise dos dados.

## Aprendizados

Neste projeto foram aplicados conceitos de:

- Manipulação de dados com Pandas.
- Agrupamento de dados utilizando `groupby()`.
- Criação de novas colunas.
- Análise exploratória de dados.
- Visualização de dados com Matplotlib.
- Exportação automática de gráficos.
- Organização de projetos em Python.

## Autor

**Giovanna Gomes**