from pathlib import Path
import pandas as pd

PROJECT_FILE = Path(__file__).resolve().parents[1]
INPUT_FILE = PROJECT_FILE / "data" / "data.csv.gz"

def pregunta_02():

    df = pd.read_csv(INPUT_FILE, sep="\t", header=None)
    print(df)
    conteo = df.iloc[:, 0].value_counts().sort_index()
    resultado = list(conteo.items())
    return resultado

def main():
    pregunta_02()

if __name__ == "__main__":
    main()
