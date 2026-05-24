import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(
    page_title="Exoplanet Intelligence Dashboard",
    page_icon="🌌",
    layout="wide"
)

# ---------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------

st.markdown("""
<style>

.main {
    background-color: #0f172a;
    color: white;
}

.block-container {
    padding-top: 2rem;
}

h1, h2, h3 {
    color: white !important;
}

[data-testid="stMetric"] {
    background: linear-gradient(135deg, #1e293b, #334155);
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #475569;
    text-align: center;
}

.sidebar .sidebar-content {
    background-color: #111827;
}

.stDataFrame {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# TITLE SECTION
# ---------------------------------------------------

st.markdown("""
<h1 style='text-align:center;
           font-size:48px;
           color:#60a5fa;'>
Exoplanet Intelligence Dashboard
</h1>
""", unsafe_allow_html=True)

st.markdown("""
<p style='text-align:center;
          color:#cbd5e1;
          font-size:18px;'>
Advanced Analytics and Visualization of Exoplanetary Data
</p>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# LOAD DATA
# ---------------------------------------------------

@st.cache_data
def load_data():
    return pd.read_parquet(
        "data/processed/exoplanets_processed.parquet"
    )

df = load_data()

# ---------------------------------------------------
# SIDEBAR FILTERS
# ---------------------------------------------------

st.sidebar.title("Dashboard Filters")

selected_types = st.sidebar.multiselect(
    "Select Planet Type",
    options=df["planet_type"].dropna().unique(),
    default=df["planet_type"].dropna().unique()
)

year_range = st.sidebar.slider(
    "Select Discovery Year Range",
    int(df["discovery_year"].min()),
    int(df["discovery_year"].max()),
    (
        int(df["discovery_year"].min()),
        int(df["discovery_year"].max())
    )
)

filtered_df = df[
    (df["planet_type"].isin(selected_types)) &
    (df["discovery_year"] >= year_range[0]) &
    (df["discovery_year"] <= year_range[1])
]

# ---------------------------------------------------
# KPI SECTION
# ---------------------------------------------------

st.markdown("## Overall Dataset Insights")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Exoplanets",
        len(filtered_df)
    )

with col2:
    st.metric(
        "Average Planet Mass",
        round(filtered_df["planet_mass"].mean(), 2)
    )

with col3:
    st.metric(
        "Average Radius",
        round(filtered_df["planet_radius"].mean(), 2)
    )

with col4:
    st.metric(
        "Average Distance",
        round(filtered_df["distance_from_earth"].mean(), 2)
    )

# ---------------------------------------------------
# DATA PREVIEW
# ---------------------------------------------------

st.markdown("## Dataset Preview")

st.dataframe(
    filtered_df,
    use_container_width=True
)

# ---------------------------------------------------
# CHARTS SECTION
# ---------------------------------------------------

col5, col6 = st.columns(2)

# Scatter Plot
with col5:

    fig1 = px.scatter(
        filtered_df,
        x="planet_radius",
        y="planet_mass",
        color="planet_type",
        size="distance_from_earth",
        hover_name="planet_name",
        template="plotly_dark",
        title="Planet Radius vs Planet Mass"
    )

    fig1.update_layout(
        paper_bgcolor="#0f172a",
        plot_bgcolor="#0f172a",
        font_color="white"
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

# Bar Chart
with col6:

    fig2 = px.bar(
        filtered_df,
        x="planet_name",
        y="distance_from_earth",
        color="planet_type",
        template="plotly_dark",
        title="Distance From Earth"
    )

    fig2.update_layout(
        paper_bgcolor="#0f172a",
        plot_bgcolor="#0f172a",
        font_color="white",
        xaxis_tickangle=-45
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

# ---------------------------------------------------
# DISCOVERY TIMELINE
# ---------------------------------------------------

st.markdown("## Discovery Timeline")

fig3 = px.histogram(
    filtered_df,
    x="discovery_year",
    color="planet_type",
    nbins=20,
    template="plotly_dark",
    title="Exoplanet Discoveries by Year"
)

fig3.update_layout(
    paper_bgcolor="#0f172a",
    plot_bgcolor="#0f172a",
    font_color="white"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

# ---------------------------------------------------
# PLANET TYPE DISTRIBUTION
# ---------------------------------------------------

st.markdown("## Planet Type Distribution")

fig4 = px.pie(
    filtered_df,
    names="planet_type",
    template="plotly_dark",
    title="Planet Type Composition"
)

fig4.update_layout(
    paper_bgcolor="#0f172a",
    font_color="white"
)

st.plotly_chart(
    fig4,
    use_container_width=True
)

# ---------------------------------------------------
# TEMPERATURE ANALYSIS
# ---------------------------------------------------

st.markdown("## Star Temperature Analysis")

fig5 = px.box(
    filtered_df,
    x="planet_type",
    y="star_temperature",
    color="planet_type",
    template="plotly_dark",
    title="Star Temperature by Planet Type"
)

fig5.update_layout(
    paper_bgcolor="#0f172a",
    plot_bgcolor="#0f172a",
    font_color="white"
)

st.plotly_chart(
    fig5,
    use_container_width=True
)

# ---------------------------------------------------
# FOOTER
# ---------------------------------------------------

st.markdown("""
<hr style='border:1px solid #334155'>
<p style='text-align:center;
          color:#94a3b8;
          font-size:14px;'>

Exoplanet Intelligence Platform | Streamlit + Plotly + Pandas

</p>
""", unsafe_allow_html=True)