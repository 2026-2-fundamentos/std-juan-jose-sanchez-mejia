from pathlib import Path

import pandas as pd

def pregunta_10():
    data_path = Path(__file__).resolve().parents[1] / "data" / "tbl0.tsv"
    df = pd.read_csv(data_path, sep="\t")
    result = (
        df.groupby("c1")["c2"]
        .apply(lambda s: ":".join(str(v) for v in sorted(s)))
        .sort_index()
        .to_frame()
    )
    return result
