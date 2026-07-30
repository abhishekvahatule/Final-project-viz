import streamlit as st
import pandas as pd
import plotly.express as px

# ------------------------------
# Page Configuration
# ------------------------------
st.set_page_config(
    page_title="FIFA World Cup Dashboard",
    page_icon="⚽",
    layout="wide"
)

st.title("⚽ FIFA World Cup 2026 Player Performance Dashboard")
st.markdown("Interactive dashboard for analyzing player and team performance.")

# ------------------------------
# Load Dataset
# ------------------------------
@st.cache_data
def load_data():
    return pd.read_csv("fifa_world_cup_2026_player_performance.csv")

df = load_data()

# ------------------------------
# Sidebar Filters
# ------------------------------
st.sidebar.header("Filters")

team = st.sidebar.multiselect(
    "Select Team",
    sorted(df["team"].unique()),
    default=sorted(df["team"].unique())
)

position = st.sidebar.multiselect(
    "Select Position",
    sorted(df["position"].unique()),
    default=sorted(df["position"].unique())
)

stage = st.sidebar.multiselect(
    "Tournament Stage",
    sorted(df["tournament_stage"].unique()),
    default=sorted(df["tournament_stage"].unique())
)

filtered_df = df[
    (df["team"].isin(team)) &
    (df["position"].isin(position)) &
    (df["tournament_stage"].isin(stage))
]

# ------------------------------
# KPI Cards
# ------------------------------
col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Players", filtered_df["player_name"].nunique())
col2.metric("Teams", filtered_df["team"].nunique())
col3.metric("Goals", int(filtered_df["goals"].sum()))
col4.metric("Assists", int(filtered_df["assists"].sum()))
col5.metric("Avg Rating", round(filtered_df["player_rating"].mean(), 2))

# ------------------------------
# Dashboard Tabs
# ------------------------------
tab1, tab2, tab3 = st.tabs([
    "📈 Player Analysis",
    "🏆 Team Analysis",
    "📊 Performance Insights"
])

# ==========================================================
# TAB 1
# ==========================================================
with tab1:

    st.subheader("Top 10 Goal Scorers")

    top_goal = (
        filtered_df.groupby("player_name")["goals"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig = px.bar(
        top_goal,
        x="player_name",
        y="goals",
        color="goals",
        color_continuous_scale="Blues",
        title="Top 10 Goal Scorers"
    )

    fig.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white"
    )

    st.plotly_chart(fig, use_container_width=True)

    # ------------------------

    st.subheader("Market Value vs Player Rating")

    fig = px.scatter(
        filtered_df,
        x="market_value_eur",
        y="player_rating",
        color="position",
        size="goals",
        hover_name="player_name",
        title="Relationship between Market Value and Player Rating"
    )

    fig.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white"
    )

    st.plotly_chart(fig, use_container_width=True)

# ==========================================================
# TAB 2
# ==========================================================
with tab2:

    st.subheader("Goals Scored by Team")

    team_goal = (
        filtered_df.groupby("team")["goals"]
        .sum()
        .sort_values(ascending=False)
        .reset_index()
    )

    fig = px.bar(
        team_goal,
        x="team",
        y="goals",
        color="goals",
        color_continuous_scale="Greens",
        title="Goals by Team"
    )

    fig.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white"
    )

    st.plotly_chart(fig, use_container_width=True)

    # ------------------------

    st.subheader("Goal Contribution by Position")

    position_goal = (
        filtered_df.groupby("position")["goals"]
        .sum()
        .reset_index()
    )

    fig = px.pie(
        position_goal,
        names="position",
        values="goals",
        title="Goal Contribution by Position"
    )

    st.plotly_chart(fig, use_container_width=True)

# ==========================================================
# TAB 3
# ==========================================================
with tab3:

    st.subheader("Top Passing Accuracy")

    passing = (
        filtered_df.groupby("player_name")["pass_accuracy"]
        .mean()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig = px.bar(
        passing,
        x="player_name",
        y="pass_accuracy",
        color="pass_accuracy",
        color_continuous_scale="Purples",
        title="Top Passing Accuracy"
    )

    st.plotly_chart(fig, use_container_width=True)

    # ------------------------

    st.subheader("Top Defensive Players")

    defense = (
        filtered_df.groupby("player_name")[
            ["tackles", "interceptions", "clearances"]
        ]
        .sum()
        .sort_values(by="tackles", ascending=False)
        .head(10)
    )

    fig = px.bar(
        defense,
        barmode="group",
        title="Defensive Performance"
    )

    st.plotly_chart(fig, use_container_width=True)

    # ------------------------

    st.subheader("Performance Correlation")

    cols = [
        "goals",
        "assists",
        "player_rating",
        "performance_score",
        "market_value_eur",
        "minutes_played",
        "pass_accuracy"
    ]

    corr = filtered_df[cols].corr()

    fig = px.imshow(
        corr,
        text_auto=True,
        color_continuous_scale="RdBu_r",
        title="Correlation Heatmap"
    )

    st.plotly_chart(fig, use_container_width=True)

# ------------------------------
# Footer
# ------------------------------
st.markdown("---")

st.markdown("""
### FIFA World Cup 2026 Player Performance Dashboard

**Created by:** Abhishek Vahatule

**Tools Used:** Python • Streamlit • Plotly • Pandas

**Dataset:** FIFA World Cup 2026 Player Performance
""")