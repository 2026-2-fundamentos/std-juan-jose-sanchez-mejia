from pathlib import Path

import pandas as pd

def pregunta_02():
    data_path = Path(__file__).resolve().parents[1] / "data" / "tbl0.tsv"
    df = pd.read_csv(data_path, sep="\t")
    return int(df.shape[1])
