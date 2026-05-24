Write-Host "Starting Exoplanet Intelligence Project Setup..." -ForegroundColor Cyan

# ---------------------------------------------------
# CREATE PROJECT FOLDERS
# ---------------------------------------------------

mkdir dashboards -ErrorAction SilentlyContinue
mkdir src -ErrorAction SilentlyContinue
mkdir data -ErrorAction SilentlyContinue
mkdir data\processed -ErrorAction SilentlyContinue

# ---------------------------------------------------
# CREATE VIRTUAL ENVIRONMENT
# ---------------------------------------------------

Write-Host "Creating Python Virtual Environment..." -ForegroundColor Yellow

py -3.11 -m venv .venv

# ---------------------------------------------------
# ACTIVATE ENVIRONMENT
# ---------------------------------------------------

Write-Host "Activating Virtual Environment..." -ForegroundColor Yellow

& .\.venv\Scripts\Activate.ps1

# ---------------------------------------------------
# UPGRADE PIP
# ---------------------------------------------------

Write-Host "Upgrading pip..." -ForegroundColor Yellow

python -m pip install --upgrade pip

# ---------------------------------------------------
# INSTALL LIBRARIES
# ---------------------------------------------------

Write-Host "Installing Required Libraries..." -ForegroundColor Yellow

pip install `
streamlit `
pandas `
plotly `
pyarrow `
numpy

# ---------------------------------------------------
# CREATE DATASET SCRIPT
# ---------------------------------------------------

Write-Host "Creating Dataset Script..." -ForegroundColor Green

@"
import pandas as pd
from pathlib import Path

data = {
    "planet_name": [
        "Kepler-22b",
        "HD 209458 b",
        "TRAPPIST-1e",
        "Proxima Cen b",
        "WASP-12b",
        "Kepler-452b",
        "TOI-700d",
        "Gliese 667 Cc",
        "Kepler-186f",
        "LHS 1140 b"
    ],

    "discovery_year": [
        2011, 1999, 2017, 2016, 2008,
        2015, 2020, 2011, 2014, 2017
    ],

    "planet_radius": [
        2.4, 1.38, 0.92, 1.10, 1.79,
        1.63, 1.19, 1.54, 1.11, 1.73
    ],

    "planet_mass": [
        36.0, 220.0, 0.77, 1.27, 450.0,
        5.0, 1.72, 3.8, 1.4, 6.98
    ],

    "orbital_period": [
        289.9, 3.5, 6.1, 11.2, 1.09,
        385.0, 37.4, 28.1, 129.9, 24.7
    ],

    "distance_from_earth": [
        600, 159, 39, 4.2, 1410,
        1400, 101, 23.6, 492, 40
    ],

    "star_temperature": [
        5518, 6075, 2559, 3042, 6300,
        5757, 3480, 3700, 3788, 3216
    ],

    "planet_type": [
        "Super Earth",
        "Gas Giant",
        "Rocky",
        "Rocky",
        "Gas Giant",
        "Super Earth",
        "Rocky",
        "Super Earth",
        "Rocky",
        "Super Earth"
    ]
}

df = pd.DataFrame(data)

Path("data/processed").mkdir(
    parents=True,
    exist_ok=True
)

df.to_parquet(
    "data/processed/exoplanets_processed.parquet",
    index=False
)

print("Dataset created successfully!")
print(df.head())
"@ | Set-Content src\data_preprocessing.py

# ---------------------------------------------------
# CREATE ADVANCED DASHBOARD
# ---------------------------------------------------

Write-Host "Creating Advanced Dashboard..." -ForegroundColor Green

@"
import streamlit as st
import pandas as pd
import plotly.express as px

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

</style>

""", unsafe_allow_html=True)

# ---------------------------------------------------
# TITLE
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

filtered_df = df[
    df["planet_type"].isin(selected_types)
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
# DATAFRAME
# ---------------------------------------------------

st.markdown("## Dataset Preview")

st.dataframe(
    filtered_df,
    use_container_width=True
)

# ---------------------------------------------------
# CHARTS
# ---------------------------------------------------

col5, col6 = st.columns(2)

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

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

with col6:

    fig2 = px.bar(
        filtered_df,
        x="planet_name",
        y="distance_from_earth",
        color="planet_type",
        template="plotly_dark",
        title="Distance From Earth"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

# ---------------------------------------------------
# HISTOGRAM
# ---------------------------------------------------

fig3 = px.histogram(
    filtered_df,
    x="discovery_year",
    color="planet_type",
    template="plotly_dark",
    title="Exoplanet Discoveries by Year"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

# ---------------------------------------------------
# PIE CHART
# ---------------------------------------------------

fig4 = px.pie(
    filtered_df,
    names="planet_type",
    template="plotly_dark",
    title="Planet Type Distribution"
)

st.plotly_chart(
    fig4,
    use_container_width=True
)

# ---------------------------------------------------
# SUCCESS MESSAGE
# ---------------------------------------------------

st.success("Dashboard Loaded Successfully!")

"@ | Set-Content dashboards\app.py

# ---------------------------------------------------
# GENERATE DATASET
# ---------------------------------------------------

Write-Host "Generating Dataset..." -ForegroundColor Green

python src\data_preprocessing.py

# ---------------------------------------------------
# RUN STREAMLIT
# ---------------------------------------------------

Write-Host "Launching Dashboard..." -ForegroundColor Cyan

streamlit run dashboards\app.py