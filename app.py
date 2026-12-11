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

        image_col, info_col = st.columns([1, 3])

        with image_col:
            player_id = int(player["PLAYER_ID"])

            headshot_url = (
                f"https://cdn.nba.com/headshots/nba/latest/1040x760/{player_id}.png"
            )

            st.markdown(
    f"""
    <img src="{headshot_url}" style="
        width: 150px;
        height: 150px;
        border-radius: 50%;
        object-fit: cover;
        object-position: top;
        border: 3px solid #D98552;
    ">
    """,
    unsafe_allow_html=True
)

        with info_col:
            st.markdown(f"""
            <div style="
                background-color: #414955;
                padding: 24px 28px;
                border-radius: 12px;
                border-left: 4px solid #D98552;
                margin-bottom: 22px;
            ">
                <div style="
                    color: #EDE3D3;
                    font-family: 'Oswald', sans-serif;
                    font-size: 32px;
                    font-weight: 600;
                    letter-spacing: 1px;
                ">
                    {player["PLAYER_NAME"]}
                </div>
                <div style="
                    color: #CFC4B2;
                    font-family: 'Manrope', sans-serif;
                    font-size: 14px;
                    margin-top: 5px;
                ">
                    {player["TEAM_ABBREVIATION"]} &nbsp; · &nbsp; {player["POSITION"]}
                </div>
            </div>
            """, unsafe_allow_html=True)
        col1, col2, col3, col4 = st.columns(4)

        score_help = (
            "Average of selected statistical percentiles among qualified "
            "players in the 2025–26 season. This is not an overall player rating."
        )

        col1.metric(
            "Scoring",
            f'{player["SCORING_SCORE"]:.1f}',
            help=score_help
        )
        col2.metric(
            "Playmaking",
            f'{player["PLAYMAKING_SCORE"]:.1f}',
            help=score_help
        )
        col3.metric(
            "Rebounding",
            f'{player["REBOUNDING_SCORE"]:.1f}',
            help=score_help
        )
        col4.metric(
            "Defense",
            f'{player["DEFENSE_SCORE"]:.1f}',
            help=score_help
        )
        st.caption(
            "Scores are percentile-based summaries among qualified players "
            "in the 2025–26 season. Higher scores indicate stronger statistical "
            "standing in the selected category. They are not a complete measure "
            "of overall player ability."
        )

        profile_tabs = st.tabs([
            "OVERVIEW",
            "SCORING",
            "PLAYMAKING",
            "REBOUNDING",
            "DEFENSE"
        ])

        with profile_tabs[0]:
            st.markdown("### SEASON STATISTICS")

            stat1, stat2, stat3, stat4, stat5 = st.columns(5)

            stat1.metric("Points", f'{player["PTS"]:.1f}')
            stat2.metric("Rebounds", f'{player["REB"]:.1f}')
            stat3.metric("Assists", f'{player["AST"]:.1f}')
            stat4.metric("Games Played", f'{player["GP"]:.0f}')
            stat5.metric("True Shooting %", f'{player["TS_PCT"] * 100:.1f}%')

            with profile_tabs[1]:
                scoring1, scoring2, scoring3 = st.columns(3)

            scoring1.metric("Scoring Score", f'{player["SCORING_SCORE"]:.1f}')
            scoring2.metric("Points per Game", f'{player["PTS"]:.1f}')
            scoring3.metric("True Shooting %", f'{player["TS_PCT"] * 100:.1f}%')

            st.write("")

            _, scoring4, scoring5, _ = st.columns([1, 1, 1, 1])

            scoring4.metric("Field Goal %", f'{player["FG_PCT"] * 100:.1f}%')
            scoring5.metric("Three-Point %", f'{player["FG3_PCT"] * 100:.1f}%')

        with profile_tabs[2]:
            playmaking1, playmaking2, playmaking3 = st.columns(3)

            playmaking1.metric("Playmaking Score", f'{player["PLAYMAKING_SCORE"]:.1f}')
            playmaking2.metric("Assists per Game", f'{player["AST"]:.1f}')
            playmaking3.metric("Assist Percentage", f'{player["AST_PCT"] * 100:.1f}%')

            st.write("")

            playmaking4, playmaking5 = st.columns(2)

            playmaking4.metric("Assist-to-Turnover", f'{player["AST_TO"]:.2f}')
            playmaking5.metric("Turnover Rate", f'{player["E_TOV_PCT"] * 100:.1f}%')

        with profile_tabs[3]:
            rebounding1, rebounding2, rebounding3, rebounding4 = st.columns(4)

            rebounding1.metric("Rebounding Score", f'{player["REBOUNDING_SCORE"]:.1f}')
            rebounding2.metric("Rebounds per Game", f'{player["REB"]:.1f}')
            rebounding3.metric("Offensive Rebound %", f'{player["OREB_PCT"] * 100:.1f}%')
            rebounding4.metric("Defensive Rebound %", f'{player["DREB_PCT"] * 100:.1f}%')

        with profile_tabs[4]:
            defense1, defense2, defense3 = st.columns(3)

            defense1.metric("Defense Score", f'{player["DEFENSE_SCORE"]:.1f}')
            defense2.metric("Steals per Game", f'{player["STL"]:.1f}')
            defense3.metric("Blocks per Game", f'{player["BLK"]:.1f}')

if page == "Player Comparison":

        st.header("Player Comparison")

        st.write("Select two NBA players to compare.")

        player_names = sorted(players["PLAYER_NAME"].dropna().unique())

        col1, col2 = st.columns(2)

        with col1:
            player_one_name = st.selectbox(
                "Select Player 1",
                player_names,
                index=0
            )

        with col2:
            player_two_name = st.selectbox(
                "Select Player 2",
                player_names,
                index=1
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


        header_left, _, header_right = st.columns([1, 1, 1])

        with header_left:
            st.markdown(
                f"<div style='text-align:center; color:#EDE3D3; "
                f"font-family:Oswald; font-size:27px; font-weight:800; letter-spacing:0.5px;'>"
                f"{player_one_name}</div>",
                unsafe_allow_html=True
            )

        with header_right:
            st.markdown(
                f"<div style='text-align:center; color:#EDE3D3; "
                f"font-family:Oswald; font-size:27px; font-weight:800; letter-spacing:0.5px;'>"
                f"{player_two_name}</div>",
                unsafe_allow_html=True
            )

        st.write("")

        for category, column in categories:

            score_one = player_one[column]
            score_two = player_two[column]

            score_col1, score_col2, score_col3 = st.columns([1, 1, 1])

            with score_col1:
                st.markdown(
                    f"<div style='text-align:center; color:#EDE3D3; "
                    f"font-family:Oswald; font-size:30px;'>{score_one:.1f}</div>",
                    unsafe_allow_html=True
                )

            with score_col2:
                st.markdown(
                    f"<div style='text-align:center; padding-top:8px; "
                    f"color:#CFC4B2; font-family:Oswald; "
                    f"font-size:17px; letter-spacing:1px;'>"
                    f"{category}</div>",
                    unsafe_allow_html=True
                )

            with score_col3:
                st.markdown(
                    f"<div style='text-align:center; color:#EDE3D3; "
                    f"font-family:Oswald; font-size:30px;'>{score_two:.1f}</div>",
                    unsafe_allow_html=True
                )



        st.markdown("### PLAYER PROFILE")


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


        import matplotlib.pyplot as plt
        import numpy as np

        chart_categories = [category.title() for category, column in categories]
        values_one = [player_one[column] for category, column in categories]
        values_two = [player_two[column] for category, column in categories]

        fig, ax = plt.subplots(figsize=(10, 4.5))

        fig.patch.set_facecolor("#303640")
        ax.set_facecolor("#303640")

        y = np.arange(len(chart_categories))
        bar_height = 0.22

        bars_one = ax.barh(
            y - bar_height / 1.5,
            values_one,
            height=bar_height,
            color="#D98552",
            label=player_one_name
        )

        bars_two = ax.barh(
            y + bar_height / 1.5,
            values_two,
            height=bar_height,
            color="#EDE3D3",
            label=player_two_name
        )

        ax.set_yticks(y)
        ax.set_yticklabels(
            chart_categories,
            color="#EDE3D3",
            fontsize=12,
            fontweight="medium"
        )

        ax.set_xlim(0, 110)
        ax.set_xticks([])
        ax.invert_yaxis()

        for spine in ax.spines.values():
            spine.set_visible(False)

        ax.tick_params(axis="y", length=0, pad=14)

        for bars in [bars_one, bars_two]:
            for bar in bars:
                width = bar.get_width()
                ax.text(
                    width + 2,
                    bar.get_y() + bar.get_height() / 2,
                    f"{width:.1f}",
                    va="center",
                    color="#EDE3D3",
                    fontsize=10,
                    fontweight="medium"
                )

        ax.legend(
            loc="upper center",
            bbox_to_anchor=(0.5, 1.12),
            ncol=2,
            frameon=False,
            labelcolor="#EDE3D3",
            fontsize=10
        )

        plt.tight_layout(pad=2)
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)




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