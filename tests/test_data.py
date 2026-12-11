import csv
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / 'data' / '2026_top50_through_week13.csv'

def test_real_player_snapshot():
    with open(PATH, newline='') as file:
        rows = list(csv.DictReader(file))
    assert len(rows) == 50
    assert rows[0]['player'] == 'Jahmyr Gibbs'
    assert float(rows[0]['ppr_points']) == 352.9
    assert set(row['position'] for row in rows) == {'QB', 'RB', 'WR', 'TE'}

def test_scoring_relationships():
    with open(PATH, newline='') as file:
        rows = list(csv.DictReader(file))
    for row in rows:
        assert float(row['ppr_points']) >= float(row['half_ppr_points']) >= float(row['standard_points'])
        assert int(row['games']) > 0
