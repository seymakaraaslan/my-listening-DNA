
# My Listening DNA - DSA210
# Load personal Spotify listening data

import pandas as pd
from pathlib import Path

DATA_FOLDER = Path("data/raw")

def load_spotify_data():
    files = list(DATA_FOLDER.glob("*.json"))

    if not files:
        print("Spotify data has not arrived yet.")
        return None

    tables = []

    for file in files:
        df = pd.read_json(file)
        tables.append(df)

    data = pd.concat(tables, ignore_index=True)

    print("Total records:", len(data))
    print("Columns:", list(data.columns))

    return data


def main():
    print("My Listening DNA")
    data = load_spotify_data()

    if data is not None:
        print(data.head())


if __name__ == "__main__":
    main()
