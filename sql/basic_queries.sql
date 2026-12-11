-- Intermediate / introductory SQL, using SQLite.
-- Load data/2026_top50_through_week13.csv into a table called player_stats.

-- 1. Top 10 players in PPR scoring
SELECT player, team, position, ppr_points
FROM player_stats
ORDER BY ppr_points DESC
LIMIT 10;

-- 2. Average fantasy output by position (only among these 50 players)
SELECT position, ROUND(AVG(ppr_points / games), 2) AS avg_points_per_game
FROM player_stats
GROUP BY position
ORDER BY avg_points_per_game DESC;

-- 3. Wide receivers with at least 10 games played
SELECT player, team, receptions, receiving_yards, ppr_points
FROM player_stats
WHERE position = 'WR' AND games >= 10
ORDER BY ppr_points DESC;

-- 4. Find players with more than 20 PPR points per game
SELECT player, position, ROUND(ppr_points / games, 2) AS ppg
FROM player_stats
WHERE ppr_points / games > 20
ORDER BY ppg DESC;
