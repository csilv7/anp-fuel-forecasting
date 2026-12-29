import pandas as pd
from pathlib import Path

BASE_DIR = Path("C:/Users/breno/Documents/Projetos em Python/anp-fuel-forecasting/")
RAW_DIR = BASE_DIR / "data/raw"
PP_DIR = BASE_DIR / "data/processed/"

path_raw_data = RAW_DIR / "vendas-combustiveis-segmento-m3.csv"

database = pd.read_csv(path_raw_data)
database["MÊS"] = database["MÊS"].replace({
    "JAN": 1, "FEV": 2, "MAR": 3, "ABR": 4, "MAI": 5, "JUN": 6,
    "JUL": 7, "AGO": 8, "SET": 9, "OUT": 10, "NOV": 11, "DEZ": 12 
})
database["DATA"] = pd.to_datetime(
    arg=database["ANO"].map(str) + "-" + database["MÊS"].map(str),
    errors="coerce"
)
database = (
    database
    .drop(columns=["ANO", "MÊS"])
    .set_index("DATA")
)

uf_condition = database["UNIDADE DA FEDERAÇÃO"]=="PARÁ"
product_condition = database["PRODUTO"]=="GASOLINA C"
segment_condition = database["SEGMENTO"]=="POSTO REVENDEDOR"

database = (
    database[(uf_condition) & (product_condition) & (segment_condition)]
    .sort_values(by=["DATA"], ascending=True)
)
database.to_csv(
    PP_DIR / "preprocessed-database.csv",
    index=False,
)