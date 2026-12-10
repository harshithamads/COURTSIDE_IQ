import streamlit as st
import plotly.graph_objects as go
st.set_page_config(
    page_title="COURTSIDE IQ",
    page_icon="🏀",
    layout="wide"
)


st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Oswald:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stHeader"] {
    background-color: #303640 !important;
}

[data-testid="stSidebar"] {
    background-color: #252B34;
}

header[data-testid="stHeader"] {
    background-color: #303640 !important;
}

/* Main interface font */
html, body, [class*="css"] {
    font-family: 'Manrope', sans-serif;
}

/* Section headings */
h1, h2, h3 {
    font-family: 'Oswald', sans-serif !important;
    color: #EDE3D3 !important;
    font-weight: 600;
}

/* Logo */
.brand-title {
    font-family: 'Oswald', sans-serif;
    font-size: 64px;
    font-weight: 600;
    letter-spacing: 2px;
    color: #EDE3D3;
}

.brand-title span {
    color: #D98552;
}

/* Body text and labels */
p, label, [data-testid="stSidebar"] {
    font-family: 'Manrope', sans-serif;
    color: #C5C3BC;
}

/* Search fields */
[data-testid="stTextInput"] input,
[data-testid="stSelectbox"] div {
    font-family: 'Manrope', sans-serif;
}

[data-testid="stTextInput"] input {
    background-color: #414955;
    color: #EDE3D3;
    border: 1px solid #59616B;
    border-radius: 10px;
}

/* Comparison table styling */
[data-testid="stDataFrame"] {
    color: #CFC4B2;
}

[data-testid="stDataFrame"] * {
    color: #CFC4B2 !important;
}

</style>
""", unsafe_allow_html=True)


st.title("🏀 COURTSIDE IQ")
st.subheader("NBA Player Scouting & Intelligence Platform")
import pandas as pd

players = pd.read_csv("nba_player_evaluations_2025_26.csv")
page = st.sidebar.radio(
    "Navigation",
    ["Player Search", "Player Comparison"]
)


if page == "Player Search":

    st.header("Player Search")

    search_name = st.text_input("Search for an NBA player")

    if search_name:

        results = players[
            players["PLAYER_NAME"].str.contains(
                search_name,
                case=False,
                na=False
            )
        ]

        matching_names = results["PLAYER_NAME"].drop_duplicates().tolist()

        if matching_names:
            st.write("Select a player:")

            for name in matching_names:
                if st.button(name, key=name):
                    st.session_state["selected_player"] = name

        else:
            st.warning("No matching players found.")

    if "selected_player" in st.session_state:

        player = players[
            players["PLAYER_NAME"] == st.session_state["selected_player"]
        ].iloc[0]

        st.subheader(player["PLAYER_NAME"])

        st.caption(
            f'{player["TEAM_ABBREVIATION"]} · {player["POSITION"]}'
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Scoring", f'{player["SCORING_SCORE"]:.1f}')
        col2.metric("Playmaking", f'{player["PLAYMAKING_SCORE"]:.1f}')
        col3.metric("Rebounding", f'{player["REBOUNDING_SCORE"]:.1f}')
        col4.metric("Defense", f'{player["DEFENSE_SCORE"]:.1f}')

        st.markdown("### PLAYER STATISTICS")

        stat1, stat2, stat3, stat4, stat5 = st.columns(5)

        stat1.metric("Points", f'{player["PTS"]:.1f}')
        stat2.metric("Rebounds", f'{player["REB"]:.1f}')
        stat3.metric("Assists", f'{player["AST"]:.1f}')
        stat4.metric("Games Played", f'{player["GP"]:.0f}')
        stat5.metric("True Shooting %", f'{player["TS_PCT"] * 100:.1f}%')

if page == "Player Comparison":

    st.header("Player Comparison")

    st.write("Select two NBA players to compare.")

    player_names = sorted(players["PLAYER_NAME"].dropna().unique())

    col1, col2 = st.columns(2)

    with col1:
        player_one_name = st.selectbox(
            "Select first player",
            player_names,
            key="comparison_player_one"
        )

    with col2:
        player_two_name = st.selectbox(
            "Select second player",
            player_names,
            index=1,
            key="comparison_player_two"
        )

    player_one = players[
        players["PLAYER_NAME"] == player_one_name
    ].iloc[0]

    player_two = players[
        players["PLAYER_NAME"] == player_two_name
    ].iloc[0]

    st.markdown("### PLAYER EVALUATION")
    st.caption(
    "Scores are percentile-based statistical summaries among qualified "
    "players in the 2025–26 season. They reflect selected statistical "
    "indicators, not a complete measure of basketball ability or overall "
    "player impact."
)
    st.markdown("""
    <style>
    .score-card {
        background-color: #414955;
        padding: 18px;
        border-radius: 12px;
        border: 1px solid #59616B;
        margin-bottom: 12px;
    }
    .score-label {
        color: #CFC4B2;
        font-family: 'Manrope', sans-serif;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 1.5px;
    }
    .score-number {
        color: #EDE3D3;
        font-family: 'Oswald', sans-serif;
        font-size: 34px;
        margin-top: 5px;
    }
    .score-detail {
        color: #CFC4B2;
        font-family: 'Manrope', sans-serif;
        font-size: 12px;
        margin-top: 4px;
    }
    .score-winner {
        color: #D98552;
        font-weight: 800;
    }
    </style>
    """, unsafe_allow_html=True)

    categories = [
        ("SCORING", "SCORING_SCORE"),
        ("PLAYMAKING", "PLAYMAKING_SCORE"),
        ("REBOUNDING", "REBOUNDING_SCORE"),
        ("DEFENSE", "DEFENSE_SCORE")
    ]

    card_columns = st.columns(4)

    for i, (category, column) in enumerate(categories):

        score_one = player_one[column]
        score_two = player_two[column]

        if score_one > score_two:
            winner = player_one_name
        elif score_two > score_one:
            winner = player_two_name
        else:
            winner = "Tied"

        with card_columns[i]:
            st.markdown(f"""
            <div class="score-card">
                <div class="score-label">{category}</div>
                <div class="score-number">{score_one:.1f}</div>
                <div class="score-detail">{player_one_name}</div>
                <div class="score-number">{score_two:.1f}</div>
                <div class="score-detail">{player_two_name}</div>
                <div class="score-detail score-winner">
                    Leader: {winner}
                </div>
            </div>
            """, unsafe_allow_html=True)
    col1, col2 = st.columns(2)

    with col1:
        st.subheader(player_one["PLAYER_NAME"])
        st.metric("Scoring", f'{player_one["SCORING_SCORE"]:.1f}')
        st.metric("Playmaking", f'{player_one["PLAYMAKING_SCORE"]:.1f}')
        st.metric("Rebounding", f'{player_one["REBOUNDING_SCORE"]:.1f}')
        st.metric("Defense", f'{player_one["DEFENSE_SCORE"]:.1f}')

    with col2:
        st.subheader(player_two["PLAYER_NAME"])
        st.metric("Scoring", f'{player_two["SCORING_SCORE"]:.1f}')
        st.metric("Playmaking", f'{player_two["PLAYMAKING_SCORE"]:.1f}')
        st.metric("Rebounding", f'{player_two["REBOUNDING_SCORE"]:.1f}')
        st.metric("Defense", f'{player_two["DEFENSE_SCORE"]:.1f}')

    st.caption(
        "A visual comparison of both players across four statistical categories."
    )
    st.markdown("""
    <div style="
        text-align: left;
        color: #EDE3D3;
        font-family: 'Oswald', sans-serif;
        font-size: 24px;
        font-weight: 600;
        letter-spacing: 1px;
    ">
        PLAYER PROFILE
    </div>
    """, unsafe_allow_html=True)
    categories_radar = [
        "Scoring",
        "Playmaking",
        "Rebounding",
        "Defense"
    ]

    values_one = [
        player_one["SCORING_SCORE"],
        player_one["PLAYMAKING_SCORE"],
        player_one["REBOUNDING_SCORE"],
        player_one["DEFENSE_SCORE"]
    ]

    values_two = [
        player_two["SCORING_SCORE"],
        player_two["PLAYMAKING_SCORE"],
        player_two["REBOUNDING_SCORE"],
        player_two["DEFENSE_SCORE"]
    ]

    fig = go.Figure()

    fig.add_trace(go.Scatterpolar(
        r=values_one + [values_one[0]],
        theta=categories_radar + [categories_radar[0]],
        fill="toself",
        name=player_one_name,
        line=dict(color="#D98552", width=3),
        fillcolor="rgba(217, 133, 82, 0.20)"
    ))

    fig.add_trace(go.Scatterpolar(
        r=values_two + [values_two[0]],
        theta=categories_radar + [categories_radar[0]],
        fill="toself",
        name=player_two_name,
        line=dict(color="#EDE3D3", width=3),
        fillcolor="rgba(237, 227, 211, 0.15)"
    ))

    fig.update_layout(
        polar=dict(
            bgcolor="#303640",
            radialaxis=dict(
                visible=True,
                range=[0, 100],
                tickfont=dict(color="#CFC4B2", size=10),
                gridcolor="#59616B",
                linecolor="#59616B"
            ),
            angularaxis=dict(
                tickfont=dict(
                    color="#EDE3D3",
                    size=13,
                    family="Manrope"
                ),
                gridcolor="#59616B",
                linecolor="#59616B"
            )
        ),
        paper_bgcolor="#303640",
        font=dict(color="#EDE3D3", family="Manrope"),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=-0.2,
            xanchor="center",
            x=0.5
        ),
        height=420,
        margin=dict(l=50, r=50, t=30, b=70)
    )

    st.plotly_chart(fig, use_container_width=True)
    st.markdown("### CATEGORY BREAKDOWN")

    st.caption("Compare each player's statistical standing across the four categories.")

    for category, column in categories:

        score_one = player_one[column]
        score_two = player_two[column]

        st.markdown(f"""
        <div style="margin-top: 22px; margin-bottom: 8px;">
            <div style="
                color: #EDE3D3;
                font-family: 'Oswald', sans-serif;
                font-size: 19px;
                letter-spacing: 1px;
            ">
                {category}
            </div>
        </div>

        <div style="display: flex; align-items: center; gap: 12px; margin-bottom: 9px;">
            <div style="width: 115px; color: #D98552; font-size: 13px;">
                {player_one_name}
            </div>
            <div style="flex: 1; background: #414955; height: 12px; border-radius: 10px; overflow: hidden;">
                <div style="width: {score_one}%; background: #D98552; height: 12px; border-radius: 10px;"></div>
            </div>
            <div style="width: 42px; color: #EDE3D3; text-align: right; font-weight: 700;">
                {score_one:.1f}
            </div>
        </div>

        <div style="display: flex; align-items: center; gap: 12px; margin-bottom: 12px;">
            <div style="width: 115px; color: #CFC4B2; font-size: 13px;">
                {player_two_name}
            </div>
            <div style="flex: 1; background: #414955; height: 12px; border-radius: 10px; overflow: hidden;">
                <div style="width: {score_two}%; background: #CFC4B2; height: 12px; border-radius: 10px;"></div>
            </div>
            <div style="width: 42px; color: #EDE3D3; text-align: right; font-weight: 700;">
                {score_two:.1f}
            </div>
        </div>
        """, unsafe_allow_html=True)
    st.markdown("### SEASON STATISTICS")

    st.caption("2025–26 regular season · Per-game averages unless stated otherwise")

    comparison_stats = {
        "Points per game": "PTS",
        "Rebounds per game": "REB",
        "Assists per game": "AST",
        "Steals per game": "STL",
        "Blocks per game": "BLK",
        "Field goal %": "FG_PCT",
        "Three-point %": "FG3_PCT",
        "Free throw %": "FT_PCT",
        "Games played": "GP"
    }

    stats_table = pd.DataFrame({
        "Statistic": comparison_stats.keys(),
        player_one_name: [
            player_one[column] for column in comparison_stats.values()
        ],
        player_two_name: [
            player_two[column] for column in comparison_stats.values()
        ]
    })

           # Format season statistics for display
    display_table = stats_table.copy()

    percentage_rows = [
        "Field goal %",
        "Three-point %",
        "Free throw %"
    ]

    for row in percentage_rows:
        display_table.loc[
            display_table["Statistic"] == row,
            [player_one_name, player_two_name]
        ] = display_table.loc[
            display_table["Statistic"] == row,
            [player_one_name, player_two_name]
        ].apply(lambda column: column * 100)

    for player in [player_one_name, player_two_name]:
        display_table[player] = display_table[player].map(
            lambda value: f"{value:.1f}"
        )

    for row in percentage_rows:
        display_table.loc[
            display_table["Statistic"] == row,
            [player_one_name, player_two_name]
        ] = display_table.loc[
            display_table["Statistic"] == row,
            [player_one_name, player_two_name]
        ].map(lambda value: f"{value}%")
            # Highlight the higher statistical value
    for index, row in stats_table.iterrows():

        stat_name = row["Statistic"]

        if stat_name == "Games played":
            continue

        if row[player_one_name] > row[player_two_name]:
            display_table.loc[index, player_one_name] = (
                f'<span class="stat-leader">{display_table.loc[index, player_one_name]}</span>'
            )

        elif row[player_two_name] > row[player_one_name]:
            display_table.loc[index, player_two_name] = (
                f'<span class="stat-leader">{display_table.loc[index, player_two_name]}</span>'
            )

    st.markdown("""
    <style>
    .comparison-table {
        width: 100%;
        border-collapse: collapse;
        font-family: 'Manrope', sans-serif;
        border-radius: 10px;
        overflow: hidden;
    }

    .comparison-table thead th {
        background-color: #252B34;
        color: #EDE3D3;
        font-family: 'Oswald', sans-serif;
        font-size: 15px;
        font-weight: 500;
        letter-spacing: 1.2px;
        padding: 16px;
        text-align: center;
        border-bottom: 2px solid #D98552;
    }

    .comparison-table thead th:first-child {
        text-align: left;
    }

    .comparison-table tbody td {
        padding: 14px 16px;
        text-align: center;
        color: #CFC4B2;
        border-bottom: 1px solid #59616B;
        font-size: 14px;
    }

    .comparison-table tbody tr:nth-child(odd) {
        background-color: #414955;
    }

    .comparison-table tbody tr:nth-child(even) {
        background-color: #363D47;
    }

    .comparison-table tbody td:first-child {
        color: #EDE3D3;
        text-align: left;
        font-weight: 600;
    }
    .comparison-table .stat-leader {
    color: #D98552 !important;
    font-weight: 800;
}
    </style>
    """, unsafe_allow_html=True)

    st.markdown(
    display_table.to_html(
        index=False,
        classes="comparison-table",
        escape=False
    ),
    unsafe_allow_html=True
)