# Modelos de Previsão à Série Histórica de Vendas de Combustíveis por Segmento usando dados abertos da *Agência Nacional do Petróleo, Gás Natural e Biocombustíveis* do Brasil

Análise e previsão de séries temporais utilizando dados públicos da Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP), com aplicação de modelos estatísticos clássicos e avaliação de desempenho preditivo.

## Sobre o projeto

O mercado brasileiro de combustíveis apresenta dinâmicas de consumo influenciadas por fatores econômicos, sazonais e estruturais. Compreender o comportamento histórico das vendas e investigar sua previsibilidade constitui uma aplicação relevante de métodos estatísticos para séries temporais.

Este projeto propõe uma análise exploratória e preditiva da **Série Histórica de Vendas de Combustíveis por Segmento**, disponibilizada pela Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP).

A proposta consiste em desenvolver um fluxo de análise reproduzível, desde a preparação dos dados até a avaliação de modelos de previsão, utilizando Python como principal ferramenta computacional.

O estudo será apresentado por meio de um relatório técnico desenvolvido em Quarto, integrando código, visualizações, interpretação estatística e discussão dos resultados.

## Objetivos

### Objetivo geral

Investigar o comportamento temporal das vendas de combustíveis no Brasil e avaliar a capacidade preditiva de modelos estatísticos aplicados às séries históricas disponibilizadas pela ANP.

### Objetivos específicos

- Organizar e preparar os dados históricos para análise temporal.
- Investigar tendências, sazonalidade e possíveis mudanças no comportamento das séries.
- Avaliar propriedades estatísticas relevantes para a modelagem.
- Implementar modelos de suavização exponencial e modelos autorregressivos integrados.
- Comparar o desempenho preditivo utilizando métricas quantitativas.
- Documentar os procedimentos e resultados em um relatório reproduzível.

## Fonte dos dados

Os dados utilizados são provenientes da Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP).

**Base de dados:** Série Histórica de Vendas de Combustíveis por Segmento.

**Fonte institucional:** [ANP](https://www.gov.br/anp/pt-br)

A definição das séries analisadas, da abrangência geográfica e do período de observação será documentada no relatório técnico.

## Metodologia

O desenvolvimento está organizado em cinco etapas principais.

### 1. Preparação dos dados

- Importação dos dados disponibilizados pela ANP.
- Seleção das variáveis e séries de interesse.
- Tratamento de valores ausentes e inconsistências.
- Organização das observações em ordem cronológica.
- Separação temporal entre conjuntos de treinamento e teste.

### 2. Análise exploratória

- Visualização da evolução histórica das vendas.
- Investigação de tendências e padrões sazonais.
- Decomposição das séries temporais.
- Análise das funções de autocorrelação (ACF) e autocorrelação parcial (PACF).

### 3. Diagnóstico estatístico

Serão considerados procedimentos como:

- Teste de Dickey-Fuller Aumentado (ADF).
- Teste KPSS.
- Análise de estacionariedade.
- Diagnóstico de autocorrelação dos resíduos.
- Teste de Ljung-Box.

### 4. Modelagem preditiva

Inicialmente, serão investigadas duas abordagens.

#### Suavização Exponencial de Holt-Winters

Família de modelos baseada na atualização recursiva dos componentes de nível, tendência e sazonalidade.

Sua aplicação permitirá investigar a capacidade de métodos de suavização exponencial de representar e extrapolar os padrões observados nas séries.

#### SARIMA

Modelo Autorregressivo Integrado de Médias Móveis Sazonal (*Seasonal Autoregressive Integrated Moving Average*).

A abordagem permite representar dependências temporais por meio de componentes autorregressivos, diferenciação e médias móveis, incluindo estruturas sazonais.

A especificação dos modelos será orientada pelas características das séries e pelos resultados dos procedimentos de diagnóstico.

### 5. Avaliação dos modelos

O desempenho preditivo será avaliado por meio de métricas como:

- MAE (*Mean Absolute Error*).
- RMSE (*Root Mean Squared Error*).
- sMAPE (*Symmetric Mean Absolute Percentage Error*).

A comparação será realizada sobre observações não utilizadas no ajuste dos modelos, respeitando a ordem temporal dos dados.

A inclusão de modelos adicionais poderá ser considerada conforme a evolução do estudo.

## Tecnologias

O projeto utiliza ou prevê a utilização das seguintes ferramentas:

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem principal |
| pandas | Manipulação e tratamento dos dados |
| NumPy | Operações numéricas |
| Matplotlib | Visualização de dados |
| statsmodels | Modelagem e diagnóstico de séries temporais |
| scikit-learn | Métricas e ferramentas auxiliares |
| Quarto | Produção do relatório técnico |
| Git e GitHub | Versionamento e disponibilização do projeto |

## Estrutura do projeto

A organização planejada do repositório é:

```text
anp-fuel-forecasting/
├── data/
│   ├── raw/             # Dados originais
│   └── processed/       # Dados tratados
├── src/
│   ├── __init__.py
│   ├── data_prep.py     # Preparação dos dados
│   ├── diagnostics.py   # Diagnósticos estatísticos
│   └── modeling.py      # Modelagem e avaliação
├── report.qmd           # Relatório técnico em Quarto
├── _quarto.yml          # Configurações do Quarto
├── requirements.txt     # Dependências Python
├── .gitignore
└── README.md
```

A estrutura poderá ser ajustada durante o desenvolvimento.

## Reprodutibilidade

O projeto busca organizar os procedimentos de forma que as análises possam ser reproduzidas a partir dos dados originais.

### Requisitos

- Python 3.10 ou superior, sujeito à compatibilidade das dependências.
- Git.
- Quarto, para a geração do relatório.

### Clonagem do repositório

```bash
git clone https://github.com/csilv7/anp-fuel-forecasting.git
cd anp-fuel-forecasting
```

### Criação do ambiente virtual

```bash
python -m venv .venv
```

No Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Instalação das dependências

```bash
python -m pip install -r requirements.txt
```

### Geração do relatório

Com o Quarto instalado:

```bash
quarto render report.qmd
```

A execução completa dependerá da implementação dos módulos e da disponibilização dos dados necessários.

## Resultados

O projeto encontra-se em desenvolvimento.

Os resultados serão apresentados no relatório técnico, contemplando:

- Caracterização das séries temporais.
- Diagnósticos estatísticos.
- Ajuste dos modelos.
- Previsões e intervalos de previsão, quando aplicáveis.
- Comparação do desempenho preditivo.
- Discussão das limitações metodológicas.

## Status do projeto

**Em desenvolvimento.**

Etapas previstas:

- [ ] Preparação e validação dos dados.
- [ ] Análise exploratória das séries.
- [ ] Diagnósticos estatísticos.
- [ ] Implementação de Holt-Winters.
- [ ] Implementação de SARIMA.
- [ ] Avaliação comparativa dos modelos.
- [ ] Finalização do relatório técnico.

## Considerações finais

Este repositório constitui um exercício aplicado de análise de séries temporais, com ênfase na utilização de dados públicos, na fundamentação estatística e na reprodutibilidade computacional.

O objetivo não é apenas produzir previsões, mas compreender as características dos dados, justificar as escolhas metodológicas e avaliar criticamente os resultados obtidos.

## Autor

**Breno C R Silva** | **Estatístico** | **Analista de Dados**

Projeto desenvolvido para fins de estudo, prática de modelagem estatística e composição de portfólio em análise de dados.

## Licença

A definição de uma licença para o código será considerada durante o desenvolvimento do projeto.

Os dados utilizados permanecem sujeitos às condições de uso estabelecidas pela fonte original.