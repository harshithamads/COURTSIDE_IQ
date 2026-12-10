
from nba_api.stats.endpoints import leaguedashplayerstats

stats = leaguedashplayerstats.LeagueDashPlayerStats(
    season="2025-26",
    per_mode_detailed="PerGame"
)

players = stats.get_data_frames()[0]
# Retrieve advanced NBA player statistics

advanced_stats = leaguedashplayerstats.LeagueDashPlayerStats(
    season="2025-26",
    measure_type_detailed_defense="Advanced",
    per_mode_detailed="PerGame"
)

advanced_players = advanced_stats.get_data_frames()[0]

print("\n===== ADVANCED API RESPONSE =====")

print("Dataset shape:", advanced_players.shape)

print("\nADVANCED API COLUMNS:")
print(advanced_players.columns.tolist())

print("\nFIRST 3 ADVANCED PLAYER RECORDS:")
print(advanced_players.head(3).to_string(index=False))
print("NUMBER OF PLAYERS:", len(players))

print("\nTOTAL MISSING VALUES:")
print(players.isnull().sum().sum())

print("\nCOLUMNS WITH MISSING VALUES:")
print(players.columns[players.isnull().any()].tolist())

print("\nDUPLICATE PLAYER IDS:")
print(players["PLAYER_ID"].duplicated().sum())

print("\nSAMPLE PLAYER DATA:")
print(
    players[
        ["PLAYER_NAME", "TEAM_ABBREVIATION", "GP", "PTS", "REB", "AST"]
    ].head(10).to_string(index=False)
)

print("\nSTATISTICAL SUMMARY:")
print(players[["GP", "PTS", "REB", "AST"]].describe())

print("\nPLAYER STAT CATEGORIES:")

print("Scoring:")
print(["PTS", "FGM", "FGA", "FG_PCT", "FG3M", "FG3_PCT", "FT_PCT"])

print("\nRebounding:")
print(["OREB", "DREB", "REB"])

print("\nPlaymaking:")
print(["AST", "TOV"])

print("\nDefense:")
print(["STL", "BLK", "BLKA"])
print("\nCHECKING AVAILABLE PLAYER POSITION DATA:")
print("POSITION column exists:", "POSITION" in players.columns)
from nba_api.stats.endpoints import commonplayerinfo

player_info = commonplayerinfo.CommonPlayerInfo(player_id=2544)

player_details = player_info.get_data_frames()[0]

print("\nTEST PLAYER POSITION:")
print(player_details[["DISPLAY_FIRST_LAST", "POSITION"]])

import pandas as pd
import time
from nba_api.stats.endpoints import commonteamroster

# Get the unique NBA team IDs from our player stats
team_ids = players["TEAM_ID"].unique()

# Collect player positions from every team's roster
roster_list = []

for team_id in team_ids:
    if team_id == 0:
        continue

    roster = commonteamroster.CommonTeamRoster(
        team_id=int(team_id),
        season="2025-26"
    )

    roster_df = roster.get_data_frames()[0]
    roster_list.append(roster_df)

    time.sleep(0.6)

# Combine all team rosters into one dataset
all_rosters = pd.concat(roster_list, ignore_index=True)

# Keep only the player ID and position
position_df = all_rosters[["PLAYER_ID", "POSITION"]]

# Remove duplicate players
position_df = position_df.drop_duplicates(
    subset="PLAYER_ID",
    keep="last"
)
# Merge positions with player statistics

players_with_positions = players.merge(
    position_df,
    on="PLAYER_ID",
    how="left"
)
# Merge advanced statistics into player dataset

advanced_columns = [
    "PLAYER_ID",
    "USG_PCT",
    "AST_PCT",
    "AST_TO",
    "AST_RATIO",
    "E_TOV_PCT",
    "OREB_PCT",
    "DREB_PCT",
    "REB_PCT",
    "OFF_RATING",
    "DEF_RATING",
    "NET_RATING",
    "PIE"
]

players_with_positions = players_with_positions.merge(
    advanced_players[advanced_columns],
    on="PLAYER_ID",
    how="left"
)
# Verify advanced player metrics

print("\nADVANCED METRICS CHECK:")

print(
    players_with_positions[
        ["PLAYER_NAME", "USG_PCT", "AST_PCT", "AST_TO",
         "REB_PCT", "OFF_RATING", "DEF_RATING", "PIE"]
    ].head(10).to_string(index=False)
)

print("\nADVANCED STATISTICS MERGED!")
print("Total players:", len(players_with_positions))
print("Total columns:", len(players_with_positions.columns))
#


print("\nPOSITION LOOKUP RESULTS:")
print("Players in roster data:", len(position_df))

print("\nAVAILABLE POSITIONS:")
print(players_with_positions["POSITION"].value_counts())

print("\nMERGE RESULTS:")
print("Original players:", len(players))
print("Players after merge:", len(players_with_positions))

print("\nMISSING POSITIONS:")
print(players_with_positions["POSITION"].isnull().sum())

print("\nSAMPLE MERGED DATA:")
print(
    players_with_positions[
        ["PLAYER_NAME", "TEAM_ABBREVIATION", "POSITION", "PTS", "REB", "AST"]
    ].head(20).to_string(index=False)
)
print("\nPLAYERS WITH MISSING POSITIONS:")

missing_positions = players_with_positions[
    players_with_positions["POSITION"].isnull()
]

print(
    missing_positions[
        ["PLAYER_NAME", "TEAM_ABBREVIATION", "GP", "PTS"]
    ].to_string(index=False)
)

print("\nTOTAL PLAYERS WITH MISSING POSITIONS:")
print(len(missing_positions))
# Calculate True Shooting Percentage

players_with_positions["TS_PCT"] = (
    players_with_positions["PTS"] /
    (2 * (
        players_with_positions["FGA"] +
        0.44 * players_with_positions["FTA"]
    ))
)

print("\nTOP 10 PLAYERS BY TRUE SHOOTING PERCENTAGE:")

print(
    players_with_positions[
        ["PLAYER_NAME", "TEAM_ABBREVIATION", "PTS", "TS_PCT"]
    ]
    .sort_values("TS_PCT", ascending=False)
    .head(10)
    .to_string(index=False)
)
# Filter players with at least 20 games played

qualified_players = players_with_positions[
    players_with_positions["GP"] >= 20
]
print("\nQUALIFIED PLAYER POSITION DISTRIBUTION:")
print(qualified_players["POSITION"].value_counts(dropna=False))

print("\nTOP 10 PLAYERS BY TRUE SHOOTING PERCENTAGE (20+ GAMES):")

print(
    qualified_players[
        ["PLAYER_NAME", "TEAM_ABBREVIATION", "GP", "PTS", "TS_PCT"]
    ]
    .sort_values("TS_PCT", ascending=False)
    .head(10)
    .to_string(index=False)
)
# Calculate Effective Field Goal Percentage

players_with_positions["EFG_PCT"] = (
    (players_with_positions["FGM"] + 0.5 * players_with_positions["FG3M"])
    / players_with_positions["FGA"]
)

# Filter players with at least 20 games
qualified_players = players_with_positions[
    players_with_positions["GP"] >= 20
]

print("\nTOP 10 PLAYERS BY EFFECTIVE FIELD GOAL PERCENTAGE (20+ GAMES):")

print(
    qualified_players[
        ["PLAYER_NAME", "TEAM_ABBREVIATION", "GP", "PTS", "EFG_PCT"]
    ]
    .sort_values("EFG_PCT", ascending=False)
    .head(10)
    .to_string(index=False)
)

# Calculate Assist-to-Turnover Ratio

players_with_positions["AST_TO_RATIO"] = (
    players_with_positions["AST"] /
    players_with_positions["TOV"].replace(0, float("nan"))
)

print("\nTOP 10 PLAYERS BY ASSIST-TO-TURNOVER RATIO (20+ GAMES):")

print(
    players_with_positions[
        players_with_positions["GP"] >= 20
    ][
        ["PLAYER_NAME", "TEAM_ABBREVIATION", "GP", "AST", "TOV", "AST_TO_RATIO"]
    ]
    .sort_values("AST_TO_RATIO", ascending=False)
    .head(10)
    .to_string(index=False)
)
# Display top rebounders

print("\nTOP 10 PLAYERS BY REBOUNDS PER GAME (20+ GAMES):")

print(
    players_with_positions[
        players_with_positions["GP"] >= 20
    ][
        ["PLAYER_NAME", "TEAM_ABBREVIATION", "GP", "OREB", "DREB", "REB"]
    ]
    .sort_values("REB", ascending=False)
    .head(10)
    .to_string(index=False)
)
# Defensive statistics

print("\nTOP 10 PLAYERS BY STEALS PER GAME (20+ GAMES):")

print(
    players_with_positions[
        players_with_positions["GP"] >= 20
    ][
        ["PLAYER_NAME", "TEAM_ABBREVIATION", "GP", "STL", "BLK", "BLKA"]
    ]
    .sort_values("STL", ascending=False)
    .head(10)
    .to_string(index=False)
)

print("\nTOP 10 PLAYERS BY BLOCKS PER GAME (20+ GAMES):")

print(
    players_with_positions[
        players_with_positions["GP"] >= 20
    ][
        ["PLAYER_NAME", "TEAM_ABBREVIATION", "GP", "STL", "BLK", "BLKA"]
    ]
    .sort_values("BLK", ascending=False)
    .head(10)
    .to_string(index=False)
)
# Check statistics selected for player evaluation

# Select statistics for player evaluation

evaluation_stats = [
    # Scoring
    "PTS",
    "TS_PCT",
    "EFG_PCT",

    # Playmaking
    "AST_PCT",
    "AST_TO",
    "AST_RATIO",

    # Rebounding
    "REB_PCT",
    "OREB_PCT",
    "DREB_PCT",

    # Defense
    "STL",
    "BLK"
]

print("\nSTATISTICS SELECTED FOR PLAYER EVALUATION:")
print(evaluation_stats)

# Filter players for evaluation

qualified_players = players_with_positions[
    players_with_positions["GP"] >= 20
].copy()
# Create broader position groups
def assign_position_group(position):
    if position in ["G", "G-F", "F-G"]:
        return "Guard"
    elif position in ["F", "F-C", "C-F"]:
        return "Forward"
    elif position == "C":
        return "Center"
    else:
        return "Unknown"


qualified_players["POSITION_GROUP"] = (
    qualified_players["POSITION"].apply(assign_position_group)
)

print("\nSIMPLIFIED POSITION GROUPS:")
print(qualified_players["POSITION_GROUP"].value_counts())

# Calculate scoring percentiles within known position groups

known_position_players = qualified_players["POSITION_GROUP"] != "Unknown"

for stat in ["PTS", "TS_PCT"]:
    percentile_column = stat + "_POSITION_PERCENTILE"

    qualified_players[percentile_column] = float("nan")

    qualified_players.loc[known_position_players, percentile_column] = (
        qualified_players.loc[known_position_players]
        .groupby("POSITION_GROUP")[stat]
        .rank(pct=True) * 100
    )

print("\nPOSITION-ADJUSTED SCORING PERCENTILES CALCULATED!")
print("Players included:", known_position_players.sum())
print("Players excluded due to unknown position:", (~known_position_players).sum())
print("\nPLAYER EVALUATION SAMPLE:")
print("Total players:", len(qualified_players))
print("Minimum games required: 20")
# Calculate percentile rankings for points per game

qualified_players["PTS_PERCENTILE"] = (
    qualified_players["PTS"].rank(pct=True) * 100
)

print("\nTOP 10 PLAYERS BY SCORING PERCENTILE:")

print(
    qualified_players[
        ["PLAYER_NAME", "TEAM_ABBREVIATION", "PTS", "PTS_PERCENTILE"]
    ]
    .sort_values("PTS_PERCENTILE", ascending=False)
    .head(10)
    .to_string(index=False)
)

# Calculate percentile rankings for all evaluation statistics

for stat in evaluation_stats:

    qualified_players[stat + "_PERCENTILE"] = (
        qualified_players[stat].rank(pct=True) * 100
    )

print("\nALL PLAYER PERCENTILES CALCULATED!")

print(
    qualified_players[
        [
            "PLAYER_NAME",
            "PTS_PERCENTILE",
            "TS_PCT_PERCENTILE",
            "EFG_PCT_PERCENTILE",
            "AST_PCT_PERCENTILE",
            "AST_TO_PERCENTILE",
            "AST_RATIO_PERCENTILE",
            "REB_PCT_PERCENTILE",
            "OREB_PCT_PERCENTILE",
            "DREB_PCT_PERCENTILE",
            "STL_PERCENTILE",
            "BLK_PERCENTILE"
        ]
    ]
    .head(10)
    .round(2)
    .to_string(index=False)
)
# Reverse turnover percentage percentile so fewer turnovers = higher score

qualified_players["E_TOV_PCT_PERCENTILE"] = (
    (1 - qualified_players["E_TOV_PCT"].rank(pct=True)) * 100
)

print("\nTOP 10 PLAYERS BY TURNOVER CONTROL:")

print(
    qualified_players[
        ["PLAYER_NAME", "E_TOV_PCT", "E_TOV_PCT_PERCENTILE"]
    ]
    .sort_values("E_TOV_PCT_PERCENTILE", ascending=False)
    .head(10)
    .to_string(index=False)
)
# Organize evaluation statistics into categories

scoring_stats = [
    "PTS_PERCENTILE",
    "TS_PCT_PERCENTILE"
]
playmaking_stats = [
    "AST_PCT_PERCENTILE",
    "AST_TO_PERCENTILE",
    "E_TOV_PCT_PERCENTILE"
]

rebounding_stats = [
    "REB_PCT_PERCENTILE",
    "OREB_PCT_PERCENTILE",
    "DREB_PCT_PERCENTILE"
]

defense_stats = [
    "STL_PERCENTILE",
    "BLK_PERCENTILE"
]
# Calculate player category scores

qualified_players["SCORING_SCORE"] = (
    qualified_players[scoring_stats].mean(axis=1)
)


qualified_players["PLAYMAKING_SCORE"] = (
    qualified_players[playmaking_stats].mean(axis=1)
)

qualified_players["REBOUNDING_SCORE"] = (
    qualified_players[rebounding_stats].mean(axis=1)
)

qualified_players["DEFENSE_SCORE"] = (
    qualified_players[defense_stats].mean(axis=1)
)
# Display sample player category scores

print("\nSAMPLE PLAYER CATEGORY SCORES:")

print(
    qualified_players[
        [
            "PLAYER_NAME",
            "SCORING_SCORE",
            "PLAYMAKING_SCORE",
            "REBOUNDING_SCORE",
            "DEFENSE_SCORE"
        ]
    ].head(10).to_string(index=False)
)
# Check relationships between playmaking metrics

print("\nPLAYMAKING METRIC CORRELATIONS:")

correlation_matrix = qualified_players[
    [
        "AST_PCT_PERCENTILE",
        "AST_RATIO_PERCENTILE",
        "AST_TO_PERCENTILE",
        "E_TOV_PCT_PERCENTILE"
    ]
].corr()

print(correlation_matrix.round(2).to_string())

# Inspect available player positions

print("\nPLAYER POSITION DISTRIBUTION:")

print(
    players_with_positions["POSITION"]
    .value_counts(dropna=False)
    .to_string()
)

print("\nSAMPLE PLAYERS BY POSITION:")

print(
    players_with_positions[
        ["PLAYER_NAME", "TEAM_ABBREVIATION", "POSITION", "GP", "MIN"]
    ]
    .sort_values("POSITION")
    .head(30)
    .to_string(index=False)
)

# Inspect available position data

print("\nPOSITION DATA COLUMNS:")

print(position_df.columns.tolist())

print("\nSAMPLE POSITION RECORDS:")
print("\nPOSITION DATA COLUMNS:")
print(position_df.columns.tolist())

print("\nSAMPLE POSITION RECORDS:")
print(position_df.head(10).to_string(index=False))
# Inspect advanced NBA statistics

print("\nAVAILABLE ADVANCED STATISTICS:")

print(players_with_positions.columns.tolist())

# Check player position distribution
print("\nPLAYER POSITION DISTRIBUTION:")
print(players_with_positions["POSITION"].value_counts(dropna=False))

print("\nMISSING PLAYER POSITIONS:")
print(players_with_positions["POSITION"].isna().sum())

# Save our NBA player dataset
players_with_positions.to_csv(
    "nba_players_2025_26.csv",
    index=False
)

print("\nDATASET SAVED SUCCESSFULLY!")
# Save player evaluation results
qualified_players.to_csv(
    "nba_player_evaluations_2025_26.csv",
    index=False
)

print("\nPLAYER EVALUATIONS SAVED SUCCESSFULLY!")
