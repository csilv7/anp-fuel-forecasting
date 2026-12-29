import pandas as pd
from pathlib import Path

# https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/vendas-de-derivados-de-petroleo-e-biocombustiveis

BASE_DIR = Path(
    "C:/Users/breno/Documents/Projetos em Python/anp-fuel-forecasting/"
)
RAW_DIR = BASE_DIR / "data/raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

# URL dos dados
URL = (
    "https://www.gov.br/anp/pt-br/centrais-de-conteudo/"
    "dados-abertos/arquivos/vdpb/vcs/"
    "vendas-combustiveis-segmento-m3.csv"
)

# Leitura
database = pd.read_csv(URL, sep=";", decimal=",")

# Exportação
database.to_csv(
    RAW_DIR / "vendas-combustiveis-segmento-m3.csv",
    index=False,
)