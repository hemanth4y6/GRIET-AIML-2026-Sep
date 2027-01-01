#1
from pathlib import Path
import pandas as pd

ROLL = "42"
DATA = Path(__file__).resolve().parent / f"roll_{ROLL}"

innings = pd.read_csv(DATA / "ipl_innings.csv")
players = pd.read_csv(DATA / "ipl_players.csv")

print(len(innings), len(players))
print(list(innings.columns))
print(list(players.columns))

#(shared key uniqueness)

assert players["player_id"].is_unique

# 2 Preserve all innings 
merged = innings.merge(
    players,
    on="player_id",
    how="left",
    validate="many_to_one",
    indicator=True
)

#3 

player_totals = (
    merged.groupby(
        ["team", "player_id", "player_name"],
        as_index=False
    )["runs"]
    .sum()
    .rename(columns={"runs": "total_runs"})
)

# 4 

ranked = player_totals.sort_values(["team","total_runs","player_id"],
ascending[True,False,True]) 

winners = ranked.groupby("team").head(1)

# 5 
winners = winners[
    ["team", "player_id", "player_name", "total_runs"]
].sort_values("team").reset_index(drop=True)

print(winners)

print("Innings runs:", innings["runs"].sum())
print("Player totals:", player_totals["total_runs"].sum())

assert len(winners) == 4
assert player_totals["total_runs"].sum() == innings["runs"].sum()


# 6

print("\nWinning player totals:")
print(winners[["team", "total_runs"]])

