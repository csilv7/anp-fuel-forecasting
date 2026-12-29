# Modelos de Previsão à Série Histórica de Vendas de Combustíveis por Segmento usando dados abertos da Agência Nacional do Petróleo, Gás Natural e Biocombustíveis

## Estrura do Projeto

```text
anp-fuel-forecasting/
├── data/
│   ├── raw/                  # CSV original da ANP (imutável)
│   └── processed/            # Série já filtrada e tratada (ex: Parquet/CSV)
├── src/                      # Módulos Python reutilizáveis
│   ├── __init__.py           #
│   ├── data_prep.py          # Leitura, filtro de UF/segmento e split temporal
│   ├── diagnostics.py        # Testes ADF/KPSS, decomposição e Ljung-Box
│   └── modeling.py           # Holt-Winters, SARIMA e cálculo de métricas
├── report.qmd                # Relatório principal em Quarto (fonte do GitHub Pages)
├── _quarto.yml               # Configuração opcional de publicação (HTML / GitHub Pages)
├── requirements.txt          # Dependências fixadas (pandas, statsmodels, etc.)
├── .gitignore                # Ignora .venv/, __pycache__/ e arquivos pesados
└── README.md                 # Vitrine do projeto
```