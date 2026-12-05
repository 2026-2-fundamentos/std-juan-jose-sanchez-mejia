from pathlib import Path

import pandas as pd

def pregunta_12():
    data_path = Path(__file__).resolve().parents[1] / "data" / "tbl2.tsv"
    df = pd.read_csv(data_path, sep="\t")
    df["c5"] = df["c5a"].astype(str) + ":" + df["c5b"].astype(str)
    result = (
        df.groupby("c0")["c5"]
        .apply(lambda s: ",".join(sorted(s)))
        .reset_index()
        .sort_values("c0")
        .reset_index(drop=True)
    )
    return result
