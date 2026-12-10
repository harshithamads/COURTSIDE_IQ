import pandas as pd
players = pd.read_csv("nba_player_evaluations_2025_26.csv")

print("PLAYER DATASET LOADED!")
print("Total players:", len(players))
player_name = input("\nEnter player name: ")

results = players[
    players["PLAYER_NAME"].str.contains(
        player_name,
        case=False,
        na=False
    )
]

print("\nSEARCH RESULTS:")
print(results[[
    "PLAYER_NAME",
    "TEAM_ABBREVIATION",
    "POSITION",
    "SCORING_SCORE",
    "PLAYMAKING_SCORE",
    "REBOUNDING_SCORE",
    "DEFENSE_SCORE"
]].to_string(index=False))

# Compare two NBA players

player_one = input("\nEnter first player to compare: ")
player_two = input("Enter second player to compare: ")