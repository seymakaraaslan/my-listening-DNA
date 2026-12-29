# My Listening DNA - DSA210
# Data loading and cleaning

import pandas as pd
import mpmath as mp
import matplotlib.pyplot as plt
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
    data["dayType"] = data["endTime"].dt.day_of_week.apply(
        lambda day: "Weekend" if day >= 5 else "Weekday"
    )

    return data


def create_visualizations(data):
    output = DATA_FOLDER.parent.parent / "figures"
    output.mkdir(exist_ok=True)

    # 1. Daytime vs Nighttime
    period = data.groupby("timePeriod")["minutesPlayed"].sum() / 60

    period.plot(kind="bar", color=["#1DB954", "#34495E"])
    plt.title("Daytime vs Nighttime Listening")
    plt.ylabel("Total Listening Hours")
    plt.xlabel("")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(output / "day_night.png")
    plt.close()

    # 2. Monthly listening trends
    monthly = data.groupby("month")["minutesPlayed"].sum() / 60

    monthly.plot(kind="line", marker="o", color="#1DB954")
    plt.title("Monthly Listening Trends")
    plt.ylabel("Listening Hours")
    plt.xlabel("Month")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(output / "monthly_trends.png")
    plt.close()

    # 3. Top 10 artists
    artists = data.groupby("artistName")["minutesPlayed"].sum() / 60
    artists = artists.nlargest(10).sort_values()

    artists.plot(kind="barh", color="#1DB954")
    plt.title("Top 10 Most Listened Artists")
    plt.xlabel("Listening Hours")
    plt.ylabel("Artist")
    plt.tight_layout()
    plt.savefig(output / "top_artists.png")
    plt.close()

    # 4. Weekday vs Weekend
    daily = data.groupby("date")["minutesPlayed"].sum()

    daily.index = pd.to_datetime(daily.index)

    # Include days with no recorded listening
    all_dates = pd.date_range(daily.index.min(), daily.index.max())
    daily = daily.reindex(all_dates, fill_value=0)

    daily = daily.to_frame(name="minutesPlayed")

    daily["dayType"] = daily.index.day_of_week.map(
        lambda day: "Weekend" if day >= 5 else "Weekday"
    )

    averages = daily.groupby("dayType")["minutesPlayed"].mean()

    averages.plot(kind="bar", color=["#1DB954", "#34495E"])
    plt.title("Weekday vs Weekend Listening")
    plt.ylabel("Average Daily Listening Minutes")
    plt.xlabel("")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(output / "weekday_weekend.png")
    plt.close()

    # 5. Hourly listening patterns
    hourly = data.groupby("hour")["minutesPlayed"].sum() / 60
    hourly = hourly.reindex(range(24), fill_value=0)

    hourly.plot(kind="bar", color="#1DB954")
    plt.title("Listening Patterns by Hour")
    plt.xlabel("Hour of Day")
    plt.ylabel("Total Listening Hours")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(output / "hourly_patterns.png")
    plt.close()

    print("Charts saved successfully!")


def hypothesis_testing(data):

    dates = pd.date_range(
        pd.to_datetime(data["date"]).min(),
        pd.to_datetime(data["date"]).max()
    )

    def p_value(t, df):
        x = df / (df + t**2)
        return float(mp.betainc(
            df / 2, 0.5, 0, x, regularized=True
        ))
    def critical_t(df):
        return float(mp.findroot(
            lambda t: p_value(t, df) - 0.05,
            (1.9, 2.1)
        ))
    # Hypothesis 1: Paired t-test
    daily_period = data.groupby(
        ["date", "timePeriod"]
    )["minutesPlayed"].sum().unstack(fill_value=0)

    daily_period.index = pd.to_datetime(daily_period.index)

    daily_period = daily_period.reindex(
        index=dates,
        columns=["Daytime", "Nighttime"],
        fill_value=0
    )

    differences = (
        daily_period["Daytime"] - daily_period["Nighttime"]
    )

    n = len(differences)
    t1 = differences.mean() / (differences.std() / n**0.5)
    p1 = p_value(t1, n - 1)
    margin1 = critical_t(n - 1) * differences.std() / n**0.5

    print("95% Confidence Interval:",
          round(differences.mean() - margin1, 2),
          "to",
          round(differences.mean() + margin1, 2))
    print("Sample size:", n)
    print("Degrees of freedom:", n - 1)
    print("Mean difference:", round(differences.mean(), 2))
    print("Effect size (Cohen's dz):",
          round(differences.mean() / differences.std(), 4))

    print("\nHypothesis 1: Daytime vs Nighttime")
    print("Daytime mean:", round(daily_period["Daytime"].mean(), 2))
    print("Nighttime mean:", round(daily_period["Nighttime"].mean(), 2))
    print("T-statistic:", round(t1, 4))
    print("P-value:", p1)
    print("Reject H0" if p1 < 0.05 else "Fail to reject H0")

    # Hypothesis 2: Welch's t-test
    daily = data.groupby("date")["minutesPlayed"].sum()
    daily.index = pd.to_datetime(daily.index)
    daily = daily.reindex(dates, fill_value=0)

    weekday = daily[daily.index.day_of_week < 5]
    weekend = daily[daily.index.day_of_week >= 5]

    n1 = len(weekday)
    n2 = len(weekend)

    v1 = weekday.var() / n1
    v2 = weekend.var() / n2

    t2 = (weekday.mean() - weekend.mean()) / (v1 + v2)**0.5

    df = (v1 + v2)**2 / (
        v1**2 / (n1 - 1) + v2**2 / (n2 - 1)
    )

    p2 = p_value(t2, df)
    mean_diff = weekday.mean() - weekend.mean()
    margin2 = critical_t(df) * (v1 + v2)**0.5

    print("95% Confidence Interval:",
          round(mean_diff - margin2, 2),
          "to",
          round(mean_diff + margin2, 2))
    pooled_sd = (
    ((n1 - 1) * weekday.var() +
    (n2 - 1) * weekend.var()) / (n1 + n2 - 2)
    )**0.5

    print("Weekday sample size:", n1)
    print("Weekend sample size:", n2)
    print("Degrees of freedom:", round(df, 2))
    print("Mean difference:", round(weekday.mean() - weekend.mean(), 2))
    print("Effect size (Cohen's d):",
          round((weekday.mean() - weekend.mean()) / pooled_sd, 4))

    print("\nHypothesis 2: Weekday vs Weekend")
    print("Weekday mean:", round(weekday.mean(), 2))
    print("Weekend mean:", round(weekend.mean(), 2))
    print("T-statistic:", round(t2, 4))
    print("P-value:", p2)
    print("Reject H0" if p2 < 0.05 else "Fail to reject H0")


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

    print("Observation start:", data["date"].min())
    print("Observation end:", data["date"].max())
    print("Total observation days:",
          (data["date"].max() - data["date"].min()).days + 1)
    create_visualizations(data)
    hypothesis_testing(data)


if __name__ == "__main__":
    main()

