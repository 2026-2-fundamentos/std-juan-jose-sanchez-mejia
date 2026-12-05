from pathlib import Path

import pandas as pd

def pregunta_11():
    data_path = Path(__file__).resolve().parents[1] / "data" / "tbl1.tsv"
    df = pd.read_csv(data_path, sep="\t")
    result = (
        df.groupby("c0")["c4"]
        .apply(lambda s: ",".join(sorted(s)))
        .reset_index()
        .sort_values("c0")
        .reset_index(drop=True)
    )
    return result
