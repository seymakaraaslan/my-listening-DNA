
# My Listening DNA 🎧
### A Data-Driven Analysis of Personal Spotify Listening Behavior

**Course:** DSA210 – Introduction to Data Science  
**University:** Sabancı University  
**Academic Term:** Fall 2026

## 1. Project Overview

This project investigates my personal Spotify listening history to understand how my music consumption patterns vary across different times of the day, days of the week, and months.

The main motivation behind this project is to discover patterns in my everyday listening habits through real personal data rather than relying on my own assumptions.

## 2. Research Questions

1. Does my music listening behavior differ between daytime and nighttime?
2. Does my average daily listening time differ between weekdays and weekends?
3. How have my listening habits changed over time?
4. Which artists and hours dominate my listening history?

## 3. Dataset

The dataset was obtained directly from Spotify through a personal data request.

**Data source:** Spotify Personal Data Export

| Dataset characteristic | Value |
|---|---:|
| Original records | 15,915 |
| Cleaned records | 15,757 |
| Removed records | 158 |
| Total listening hours | 514.23 |
| Unique artists | 838 |
| Unique track names | 2,001 |
| Data retention rate | 99.01% |
| Observation start | 2025-11-18 |
| Observation end | 2026-11-19 |
| Total observation days | 367 |

### Dataset Variables

| Variable | Description |
|---|---|
| endTime | Timestamp of the end of playback |
| artistName | Name of the artist |
| trackName | Name of the track |
| msPlayed | Playback duration in milliseconds |

The original dataset is not publicly shared in order to protect personal privacy.

## 4. Methodology

The project follows a data science workflow consisting of:

1. Data collection
2. Data cleaning
3. Feature extraction
4. Exploratory data analysis
5. Data visualization
6. Statistical hypothesis testing
7. Interpretation of results

### Data Cleaning

The two music streaming history files were combined into a single pandas DataFrame.

Missing values, invalid timestamps, and records with non-positive listening durations were removed.

A total of 158 records were removed during preprocessing.

### Feature Extraction

Additional variables were created from the original dataset:

- Listening duration in minutes
- Date
- Hour of the day
- Day of the week
- Month
- Daytime or nighttime
- Weekday or weekend

Timestamps were converted to the Europe/Istanbul time zone.

Daytime was defined as 08:00–19:59, while nighttime was defined as 20:00–07:59.

Days without recorded listening within the observed date range were assigned zero listening minutes.

## 5. Exploratory Data Analysis

### 5.1 Daytime vs. Nighttime

![Daytime vs Nighttime](figures/day_night.png)

The results indicate that I spend more time listening to music during daytime than nighttime.

My average daily listening duration is 48.38 minutes during daytime and 35.69 minutes during nighttime.

### 5.2 Weekday vs. Weekend

![Weekday vs Weekend](figures/weekday_weekend.png)

My average daily listening time is higher on weekdays than on weekends.

However, further statistical testing is necessary to determine whether this difference is statistically significant.

### 5.3 Monthly Listening Trends

![Monthly Listening Trends](figures/monthly_trends.png)

My listening habits vary considerably across months.

October 2026 has the highest observed monthly listening duration. February 2026 shows considerably lower listening activity.

These variations suggest that my music consumption is not constant throughout the year.

The first and last months may represent incomplete observation periods.

### 5.4 Top 10 Most Listened Artists

![Top Artists](figures/top_artists.png)

The artist-level analysis identifies Dua Lipa as my most listened artist by total playback duration, followed by Alan Walker.

This visualization provides insight into my personal music preferences.

### 5.5 Hourly Listening Patterns

![Hourly Listening Patterns](figures/hourly_patterns.png)

Listening activity is concentrated around the afternoon and evening hours.

The lowest listening activity generally occurs during the early morning hours.

This suggests that my music consumption follows a daily routine rather than being evenly distributed throughout the day.

## 6. Hypothesis Testing

The significance level was set to 0.05 for both statistical tests.

### Hypothesis 1: Daytime vs. Nighttime

**H0:** My average daily listening time is the same during daytime and nighttime.

**H1:** My average daily listening time differs between daytime and nighttime.

**Statistical test:** Paired t-test

| Metric | Result |
|---|---:|
| Daytime mean | 48.38 minutes |
| Nighttime mean | 35.69 minutes |
| T-statistic | 3.367 |
| P-value | 0.00084 |
| Sample size (paired days) | 367 |
| Degrees of freedom | 366 |
| Mean difference | 12.70 minutes |
| 95% confidence interval | [5.28, 20.11] minutes |
| Effect size (Cohen's dz) | 0.1758 |
| Decision | Reject H0 |

Since the p-value is below 0.05, the null hypothesis is rejected.

The results provide statistically significant evidence of a difference between daytime and nighttime listening durations under the assumptions of the test.

On average, I listen to approximately 35.6% more music during daytime.
The 95% confidence interval ranges from 5.28 to 20.11 minutes and excludes zero, supporting the statistically significant difference. However, Cohen's dz of 0.1758 indicates a small standardized effect size. This demonstrates that statistical significance does not necessarily imply a large practical difference.

### Hypothesis 2: Weekday vs. Weekend

**H0:** My average daily listening time is the same on weekdays and weekends.

**H1:** My average daily listening time differs between weekdays and weekends.

**Statistical test:** Welch's independent samples t-test

| Metric | Result |
|---|---:|
| Weekday mean | 87.07 minutes |
| Weekend mean | 76.48 minutes |
| T-statistic | 1.0683 |
| P-value | 0.28668 |
| Weekday sample size | 263 |
| Weekend sample size | 104 |
| Degrees of freedom | 200.07 |
| Mean difference | 10.59 minutes |
| 95% confidence interval | [-8.96, 30.15] minutes |
| Effect size (Cohen's d) | 0.1205 |
| Decision | Fail to reject H0 |

Since the p-value is greater than 0.05, the null hypothesis cannot be rejected.

Although the observed weekday average is higher, there is insufficient statistical evidence to conclude that average listening duration differs between weekdays and weekends.

This does not prove that the two averages are equal.
The 95% confidence interval ranges from -8.96 to 30.15 minutes and includes zero, which is consistent with the hypothesis test result. Cohen's d of 0.1205 indicates a small standardized effect size. Therefore, the observed difference should be interpreted cautiously.

## 7. Key Findings
- The analysis covers 367 calendar days, from November 18, 2025, to November 19, 2026.
- Both comparisons show small standardized effect sizes, highlighting the importance of considering practical significance alongside statistical significance.
- My Spotify listening history contains more than 514 hours of music consumption.
- Daytime listening is approximately 35.6% higher than nighttime listening on a daily average basis.
- The daytime and nighttime difference is statistically significant under the test assumptions.
- Weekday listening is higher on average, but the difference is not statistically significant.
- Listening activity varies considerably across months.
- Afternoon and evening hours represent important listening periods.
- Dua Lipa is my most listened artist by playback duration.

## 8. Limitations

- The dataset represents one individual and cannot be generalized to other Spotify users.
- Listening records do not explain the reasons behind changes in music consumption.
- Playback duration does not necessarily represent active attention to music.
- Listening sessions are categorized using their ending timestamps.
- A single time zone is used throughout the analysis.
- Daily observations may not be fully independent because listening habits can be related across consecutive days.
- The statistical tests should therefore be interpreted as exploratory evidence.
- The first and last observation periods may be incomplete.
- Days without records are assumed to represent zero listening activity.
- The raw dataset is not publicly available for privacy reasons.

## 9. Conclusion

This project demonstrates how personal digital activity can be transformed into meaningful insights using data science techniques.

The analysis reveals that time of day is associated with my music listening behavior. Although I also listen to more music on weekdays on average, the statistical test does not provide sufficient evidence of a significant weekday and weekend difference.

Monthly and hourly visualizations reveal additional patterns in my listening routine.

Overall, this project helped me understand my personal music consumption habits through data-driven analysis rather than assumptions.

## 10. Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Mpmath
- GitHub
- Visual Studio Code

## 11. Repository Structure

    my-listening-DNA/
    ├── README.md
    ├── .gitignore
    ├── data/
    │   └── README.md
    ├── src/
    │   ├── analysis.py
    │   └── requirements.txt
    └── figures/
        ├── README.md
        ├── day_night.png
        ├── weekday_weekend.png
        ├── monthly_trends.png
        ├── top_artists.png
        └── hourly_patterns.png

## 12. How to Run the Project

Install the required Python libraries:

    python -m pip install -r src/requirements.txt

Create a data/raw directory and place the Spotify music streaming history JSON files inside it.

Run the analysis from the repository root:

    python src/analysis.py

The script performs data cleaning, feature extraction, visualization, and statistical hypothesis testing.

The generated charts are saved in the figures directory.

## 13. Project Status

- [x] Data collection
- [x] Data cleaning
- [x] Feature extraction
- [x] Exploratory data analysis
- [x] Data visualization
- [x] Hypothesis testing
- [x] Initial results and interpretation
- [x] Final review and improvements
