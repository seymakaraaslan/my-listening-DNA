# My Listening DNA - DSA210
# Data loading and cleaning

import pandas as pd
from pathlib import Path

DATA_FOLDER = Path(__file__).resolve().parents[1] / "data" / "raw"

def load_spotify_data():
    files = sorted(DATA_FOLDER.glob("StreamingHistory_music_*.json"))

    if not files:
        print("Spotify music files not found.")
        return None

    tables = []

    for file in files:
        df = pd.read_json(file)
        tables.append(df)

    data = pd.concat(tables, ignore_index=True)

    print("Original records:", len(data))

    return data


def clean_data(data):
    data = data.copy()

    # Convert timestamps to local time
    data["endTime"] = pd.to_datetime(
        data["endTime"], errors="coerce", utc=True
    ).dt.tz_convert("Europe/Istanbul")

    # Remove missing and invalid records
    data = data.dropna(
        subset=["endTime", "artistName", "trackName", "msPlayed"]
    )

    data = data[data["msPlayed"] > 0].copy()

    # Convert milliseconds to minutes
    data["minutesPlayed"] = data["msPlayed"] / 60000

    # Extract date and time information
    data["date"] = data["endTime"].dt.date
    data["hour"] = data["endTime"].dt.hour
    data["day"] = data["endTime"].dt.day_name()
    data["month"] = data["endTime"].dt.strftime("%Y-%m")

    # Daytime and nighttime categories
    data["timePeriod"] = data["hour"].apply(
        lambda hour: "Daytime" if 8 <= hour < 20 else "Nighttime"
    )

    # Weekday and weekend categories
    data["dayType"] = data["endTime"].dt.dayofweek.apply(
        lambda day: "Weekend" if day >= 5 else "Weekday"
    )

    return data


def main():
    print("My Listening DNA")

    data = load_spotify_data()

    if data is None:
        return

    data = clean_data(data)

    print("Cleaned records:", len(data))
    print("Total listening hours:", round(data["minutesPlayed"].sum() / 60, 2))
    print("Unique artists:", data["artistName"].nunique())
    print("Unique tracks:", data["trackName"].nunique())

    print(data.head())


if __name__ == "__main__":
    main()
