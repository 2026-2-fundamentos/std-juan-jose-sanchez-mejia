from pathlib import Path

import pandas as pd

def pregunta_09():
    data_path = Path(__file__).resolve().parents[1] / "data" / "tbl0.tsv"
    df = pd.read_csv(data_path, sep="\t")
    df["year"] = df["c3"].str.slice(0, 4)
    return df
