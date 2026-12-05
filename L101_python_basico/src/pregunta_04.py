from pathlib import Path
import pandas as pd

PROJECT_FILE = Path(__file__).resolve().parents[1]
INPUT_FILE = PROJECT_FILE / "data" / "data.csv.gz"

def pregunta_04():

    df = pd.read_csv(INPUT_FILE, sep="\t", header=None)
    conteo = list(df.iloc[:, 2].str[5:7].value_counts().sort_index().items())
    print(conteo)
    return conteo

def main():
    pregunta_04()

if __name__ == "__main__":
    main()
