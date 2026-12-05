from pathlib import Path

import pandas as pd

def pregunta_13():
    data_dir = Path(__file__).resolve().parents[1] / "data"
    tbl0 = pd.read_csv(data_dir / "tbl0.tsv", sep="\t")
    tbl2 = pd.read_csv(data_dir / "tbl2.tsv", sep="\t")
    merged = pd.merge(tbl0, tbl2, on="c0")
    return merged.groupby("c1")["c5b"].sum().sort_index()
