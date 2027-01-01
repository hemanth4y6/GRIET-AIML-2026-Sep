import pandas as pd

# 1. Load datasets, identify shared key and check unique player_id
innings = pd.read_csv("ipl_innings.csv")
players = pd.read_csv("ipl_players.csv")

assert players["player_id"].is_unique

# 2. Attach each innings row to its player, preserve all 36 innings
merged = innings.merge(
    players,
    on="player_id",
    how="left",
    validate="many_to_one"
)

assert len(merged) == 36
assert merged["player_name"].notna().all()

# 3. Combine all three match runs for each player
player_totals = (
    merged.groupby(
        ["team", "player_id", "player_name"],
        as_index=False
    )["runs"]
    .sum()
    .rename(columns={"runs": "total_runs"})
)

assert len(player_totals) == 12

# 4. Within each team, sort by total_runs descending,
#    then player_id ascending for ties, and select first player
ranked = player_totals.sort_values(
    ["team", "total_runs", "player_id"],
    ascending=[True, False, True]
)

winners = ranked.groupby("team").head(1)

# 5. Produce exact columns, check four rows and reconcile runs
winners = winners[
    ["team", "player_id", "player_name", "total_runs"]
].sort_values("team").reset_index(drop=True)

assert len(winners) == 4
assert player_totals["total_runs"].sum() == innings["runs"].sum()

print("Total innings runs:", innings["runs"].sum())
print("Total player runs:", player_totals["total_runs"].sum())
print("\nFinal winner table:")
print(winners)

# 6. Report actual results (teacher's roll 42 figures are demo-only)
print("\nActual winning player totals for this roll:")
print(winners[["team", "total_runs"]])



