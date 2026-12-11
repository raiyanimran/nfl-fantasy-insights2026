"""NFL Fantasy Analytics — 2026 season-to-date; beginner-friendly intermediate project."""
from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="NFL Fantasy Analytics 2026", page_icon="🏈", layout="wide")
DATA_FILE = Path(__file__).parent / "data" / "2026_top50_through_week13.csv"

@st.cache_data
def load_data():
    data = pd.read_csv(DATA_FILE)
    for column in data.columns:
        if column not in ["player", "team", "position"]:
            data[column] = pd.to_numeric(data[column])
    return data

data = load_data()
st.title("🏈 NFL Fantasy Analytics | 2026")
st.caption("Real NFL player season-to-date statistics · Top 50 PPR scorers · Through Week 13 · Source updated December 11, 2026")
st.info("This is a dated snapshot of the top 50 PPR scorers—not a live feed or all NFL players. Games after Week 13 are not included.")

scoring = st.sidebar.selectbox("Fantasy scoring", ["PPR", "Half-PPR", "Standard"])
points_col = {"PPR": "ppr_points", "Half-PPR": "half_ppr_points", "Standard": "standard_points"}[scoring]
positions = st.sidebar.multiselect("Positions", ["QB", "RB", "WR", "TE"], default=["QB", "RB", "WR", "TE"])
min_games = st.sidebar.slider("Minimum games played", 1, 13, 1)
filtered = data[data["position"].isin(positions) & (data["games"] >= min_games)].copy()
filtered["points_per_game"] = (filtered[points_col] / filtered["games"]).round(2)
filtered = filtered.sort_values(points_col, ascending=False)

if filtered.empty:
    st.warning("No players match your filters. Try choosing more positions or fewer minimum games.")
    st.stop()

left, mid, right = st.columns(3)
left.metric("Players shown", len(filtered))
mid.metric("Highest fantasy total", f"{filtered[points_col].max():.1f}")
right.metric("Average points per game", f"{filtered['points_per_game'].mean():.1f}")

st.subheader(f"Top players by {scoring} fantasy points")
top = filtered.head(15).sort_values(points_col)
fig = px.bar(top, x=points_col, y="player", orientation="h", color="position",
             labels={points_col: "Fantasy points", "player": "Player", "position": "Position"},
             hover_data=["team", "games", "points_per_game"])
st.plotly_chart(fig, use_container_width=True)

st.subheader("Player leaderboard")
st.dataframe(filtered[["player", "team", "position", "games", points_col,
                       "points_per_game", "passing_yards", "rushing_yards", "receiving_yards", "receptions"]],
             use_container_width=True, hide_index=True)

st.subheader("Compare players")
choices = st.multiselect("Choose up to 4 players", filtered["player"].tolist(),
                         default=filtered["player"].head(2).tolist(), max_selections=4)
if choices:
    comparison = filtered[filtered["player"].isin(choices)]
    fig = px.bar(comparison, x="player", y="points_per_game", color="position",
                 labels={"points_per_game": "Fantasy points per game", "player": "Player"})
    st.plotly_chart(fig, use_container_width=True)
    st.caption("Points per game = fantasy points ÷ games played. This measures average production, not week-to-week consistency.")

st.subheader("Performance by position")
position_summary = filtered.groupby("position", as_index=False).agg(
    players=("player", "count"), average_points_per_game=("points_per_game", "mean"))
position_summary["average_points_per_game"] = position_summary["average_points_per_game"].round(2)
st.dataframe(position_summary, hide_index=True, use_container_width=True)
st.caption("Position averages use only the players in this top-50 snapshot, so they aren't league-wide averages.")

st.download_button("Download filtered data (CSV)", filtered.to_csv(index=False),
                   file_name="nfl_fantasy_2026_filtered.csv", mime="text/csv")
st.markdown("**Data:** [2026 leaderboard](https://historicalfantasyfootballstats.com/seasons/2026) · "
            "[Source/methodology](https://historicalfantasyfootballstats.com/data) · "
            "[nflverse](https://github.com/nflverse/nflverse-data)")
