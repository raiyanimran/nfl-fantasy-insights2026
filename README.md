# NFL Fantasy Football Analytics Dashboard (2026)

A beginner-friendly **intermediate Python + basic SQL** project analyzing actual player performance in the **2026 NFL season**.

## What's included

- **50 real NFL players** and their recorded 2026 regular-season totals **through Week 13** (data source updated **December 11, 2026**).
- Interactive **PPR, Half-PPR, and Standard** scoring dropdown.
- Filters for position (QB, RB, WR, TE) and minimum games played.
- Top-player chart, searchable comparison, points-per-game calculations, position summaries, and CSV export.
- Four **basic SQL** queries (SELECT, WHERE, GROUP BY, ORDER BY and LIMIT).
- Simple Python (pandas filtering, groupby, sorting, basic arithmetic) with no machine learning or advanced SQL.

## Important data note

The dataset is **real, not simulated**, but it is a **dated top-50 snapshot**, not the entire league and not automatically updated. Only player **season totals** are provided; therefore this project does **not** claim to calculate weekly consistency or predict future performance.

**Coverage:** 2026 regular season, through Week 13; leaderboard published/updated December 11, 2026.

**Source:** [2026 Fantasy Football Leaders](https://historicalfantasyfootballstats.com/seasons/2026). Original 2026 data attributed by the source to [nflverse](https://github.com/nflverse/nflverse-data). See the [dataset description and scoring definitions](https://historicalfantasyfootballstats.com/data). We transcribed the published top-50 leaderboard fields into `data/2026_top50_through_week13.csv`. Scoring totals are from the source, not recomputed; passing interceptions and lost fumbles are not included in this compact CSV.

### Run the dashboard

1. Install [Python 3.10+](https://www.python.org/downloads/).
2. In this folder, open a terminal and run:

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

A local browser window will open.

### Try the SQL analysis

Run `python load_sqlite.py` to create an SQLite database from the CSV. Open `fantasy_2026.sqlite` in DB Browser for SQLite or another SQLite tool, then copy the queries in `sql/basic_queries.sql`.

### Project structure

```text
nfl-fantasy-analytics/
├── app.py
├── data/2026_top50_through_week13.csv
├── load_sqlite.py
├── sql/basic_queries.sql
├── tests/test_data.py
├── requirements.txt
└── README.md
```

### Questions this project answers

- Which players have the highest fantasy scores in each scoring format?
- Does the PPR setting change rankings for reception-heavy players?
- Which of the included players have the best points-per-game output?
- How do top players differ by position?

**Limitations:** This ranking covers the top 50 *by PPR*, not every NFL player. The group-average numbers are biased toward top scorers. For a broader or newer snapshot, obtain a current weekly/season dataset from nflverse and extend the CSV.
