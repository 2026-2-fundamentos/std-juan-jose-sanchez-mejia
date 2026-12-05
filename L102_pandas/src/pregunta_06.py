from pathlib import Path

import pandas as pd

def pregunta_06():
    data_path = Path(__file__).resolve().parents[1] / "data" / "tbl1.tsv"
    df = pd.read_csv(data_path, sep="\t")
    return sorted(df["c4"].str.upper().unique().tolist())
