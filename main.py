
from nba_api.stats.endpoints import leaguedashplayerstats

stats = leaguedashplayerstats.LeagueDashPlayerStats(
    season="2025-26",
    per_mode_detailed="PerGame"
)

players = stats.get_data_frames()[0]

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
# Save our NBA player dataset
players_with_positions.to_csv(
    "nba_players_2025_26.csv",
    index=False
)

print("\nDATASET SAVED SUCCESSFULLY!")
