
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import pickle

from pathlib import Path

def load_guestpulse_data():
    data_path = Path(__file__).parent / "guestpulse_data.pkl"

    with open(data_path, "rb") as file:
        data = pickle.load(file)

    return data["dashboard_data"], data["refined_reviews"]

# =====================================================
# GUESTPULSE | HOTEL INTELLIGENCE PLATFORM
# =====================================================

st.set_page_config(
    page_title="GuestPulse | Hotel Intelligence",
    page_icon="🏨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# PROFESSIONAL DESIGN SYSTEM
# =====================================================

NAVY = "#14243A"
BLUE = "#263F60"
TEAL = "#4C9995"
GOLD = "#C5A46D"
BG = "#F3F6F9"
WHITE = "#FFFFFF"
MUTED = "#718096"

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #F3F6F9;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: #14243A;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] [data-testid="stSelectbox"] {
    background: rgba(255,255,255,0.08);
    border-radius: 9px;
}

.main .block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

h1, h2, h3 {
    color: #14243A;
    font-weight: 700;
}

h1 {
    letter-spacing: -1px;
}

[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E4EAF0;
    border-radius: 13px;
    padding: 20px 22px;
    box-shadow: 0 3px 12px rgba(20,36,58,0.04);
}

[data-testid="stMetricLabel"] {
    color: #718096;
    font-size: 13px;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: #14243A;
    font-size: 29px;
    font-weight: 800;
}

.section-label {
    color: #4C9995;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 5px;
}

.hero {
    background: linear-gradient(115deg, #14243A 0%, #263F60 75%, #315D70 100%);
    padding: 30px 34px;
    border-radius: 17px;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 8px 24px rgba(20,36,58,0.12);
}

.hero h1 {
    color: white !important;
    font-size: 36px;
    margin-bottom: 4px;
}

.hero p {
    color: #D8E2EB;
    font-size: 14px;
    margin-bottom: 0;
}

.hero-tag {
    color: #C5A46D;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-bottom: 10px;
}

.recommendation-card {
    background: white;
    border: 1px solid #E4EAF0;
    border-left: 5px solid #4C9995;
    border-radius: 12px;
    padding: 19px;
    margin-bottom: 13px;
    box-shadow: 0 3px 10px rgba(20,36,58,0.035);
}

.recommendation-card h4 {
    color: #14243A;
    margin: 0 0 8px 0;
    font-size: 16px;
}

.recommendation-card p {
    color: #536477;
    font-size: 13px;
    line-height: 1.65;
    margin: 0;
}

.priority {
    color: #4C9995;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1px;
    text-transform: uppercase;
}

.insight-card {
    background: #EAF2F3;
    border-radius: 12px;
    padding: 18px;
    border: 1px solid #D8E8E8;
}

.insight-card strong {
    color: #14243A;
}

.insight-card p {
    color: #536477;
    font-size: 13px;
    margin-bottom: 0;
}

div[data-testid="stDownloadButton"] button {
    background: #14243A;
    color: white;
    border-radius: 9px;
    border: none;
    font-weight: 600;
    padding: 10px 20px;
}

div[data-testid="stDownloadButton"] button:hover {
    background: #315D70;
    color: white;
}

hr {
    border-color: #E2E8F0;
}

.stPlotlyChart {
    background: white;
    border-radius: 12px;
    padding: 8px;
    border: 1px solid #E4EAF0;
}
</style>
""", unsafe_allow_html=True)


# =====================================================
# LOAD EXISTING DATA
# =====================================================

@st.cache_data
def load_guestpulse_data():
    data_path = Path(__file__).parent / "guestpulse_data.pkl"

    with open(data_path, "rb") as file:
        data = pickle.load(file)

    return data["dashboard_data"], data["refined_reviews"]


try:
    df, refined = load_guestpulse_data()
    df = df.copy()
    refined = refined.copy()

except Exception as e:
    st.error(f"Unable to load GuestPulse data: {e}")
    st.stop()


# =====================================================
# COMPLAINT CATEGORIES
# =====================================================

complaint_columns = [
    "Staff and Customer Service",
    "Location and Transportation",
    "Cleanliness",
    "Breakfast and Food Quality",
    "Maintenance and Facilities",
    "Room Condition",
    "Noise and Disturbance",
    "Accessibility",
    "Check-in and Check-out"
]


# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.markdown("""
<div style="padding:12px 0 20px 0;">
    <div style="font-size:30px;">🏨</div>
    <div style="font-size:23px;font-weight:800;letter-spacing:1px;">
        GUESTPULSE
    </div>
    <div style="font-size:10px;letter-spacing:2px;color:#AFC5D8;">
        HOTEL INTELLIGENCE
    </div>
</div>
""", unsafe_allow_html=True)

st.sidebar.divider()

st.sidebar.markdown("### Dashboard Filters")
st.sidebar.caption("Customize your analysis below.")

platform_options = (
    ["All Platforms"] +
    sorted(df["platform"].dropna().unique().tolist())
)

hotel_options = (
    ["All Hotels"] +
    sorted(df["hotel"].dropna().unique().tolist())
)

selected_platform = st.sidebar.selectbox(
    "Review Platform",
    platform_options
)

selected_hotel = st.sidebar.selectbox(
    "Hotel",
    hotel_options
)

st.sidebar.divider()

st.sidebar.markdown("### About GuestPulse")

st.sidebar.markdown("""
GuestPulse transforms online guest feedback
into actionable hotel management insights.

**Purpose**

- Monitor guest satisfaction
- Compare platform performance
- Identify recurring complaints
- Support operational decisions
""")

st.sidebar.divider()

st.sidebar.caption("GuestPulse | Business Analytics Project")


# =====================================================
# FILTER DATA
# =====================================================

filtered_df = df.copy()
filtered_refined = refined.copy()

if selected_platform != "All Platforms":
    filtered_df = filtered_df[
        filtered_df["platform"] == selected_platform
    ]

    filtered_refined = filtered_refined[
        filtered_refined["platform"] == selected_platform
    ]

if selected_hotel != "All Hotels":
    filtered_df = filtered_df[
        filtered_df["hotel"] == selected_hotel
    ]

    filtered_refined = filtered_refined[
        filtered_refined["hotel"] == selected_hotel
    ]


# =====================================================
# HEADER
# =====================================================

st.markdown("""
<div class="hero">
    <div class="hero-tag">HOTEL PERFORMANCE & BUSINESS INTELLIGENCE</div>
    <h1>GuestPulse</h1>
    <p>Turning guest feedback into smarter hotel management decisions.</p>
</div>
""", unsafe_allow_html=True)

st.markdown(
    f'<div class="section-label">CURRENT ANALYSIS</div>',
    unsafe_allow_html=True
)

st.markdown(
    f"**Hotel:** {selected_hotel} &nbsp;&nbsp; | &nbsp;&nbsp; "
    f"**Platform:** {selected_platform}"
)

st.divider()


# =====================================================
# PERFORMANCE OVERVIEW
# =====================================================

st.markdown(
    '<div class="section-label">01 / PERFORMANCE OVERVIEW</div>',
    unsafe_allow_html=True
)

st.header("Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

total_reviews = len(filtered_df)

average_rating = (
    filtered_df["rating"].mean()
    if total_reviews > 0 else None
)

hotels_analyzed = filtered_df["hotel"].nunique()
platforms_analyzed = filtered_df["platform"].nunique()

col1.metric(
    "Total Reviews",
    f"{total_reviews:,}"
)

col2.metric(
    "Average Rating",
    f"{average_rating:.2f}/10" if average_rating is not None else "N/A"
)

col3.metric(
    "Hotels Analyzed",
    f"{hotels_analyzed:,}"
)

col4.metric(
    "Platforms",
    f"{platforms_analyzed:,}"
)

st.divider()


# =====================================================
# PLATFORM PERFORMANCE
# =====================================================

st.markdown(
    '<div class="section-label">02 / PLATFORM ANALYTICS</div>',
    unsafe_allow_html=True
)

st.header("Platform Performance")

if not filtered_df.empty:

    c1, c2 = st.columns(2)

    platform_colors = [
        "#263F60",
        "#4C9995",
        "#C5A46D",
        "#8B9FB5",
        "#6B7D91"
    ]

    with c1:

        platform_ratings = (
            filtered_df.groupby("platform")["rating"]
            .mean()
            .reset_index()
        )

        fig = px.bar(
            platform_ratings,
            x="platform",
            y="rating",
            color="platform",
            text_auto=".2f",
            title="Average Guest Rating by Platform",
            range_y=[0, 10],
            color_discrete_sequence=platform_colors
        )

        fig.update_layout(
            showlegend=False,
            plot_bgcolor="white",
            paper_bgcolor="white",
            font_color=NAVY,
            title_font_size=16,
            yaxis_title="Average Rating",
            xaxis_title="Review Platform",
            margin=dict(l=20, r=20, t=55, b=35)
        )

        st.plotly_chart(fig, use_container_width=True)

    with c2:

        platform_volume = (
            filtered_df["platform"]
            .value_counts()
            .rename_axis("platform")
            .reset_index(name="reviews")
        )

        fig = px.pie(
            platform_volume,
            names="platform",
            values="reviews",
            hole=0.62,
            title="Guest Review Distribution",
            color_discrete_sequence=platform_colors
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent+label"
        )

        fig.update_layout(
            paper_bgcolor="white",
            font_color=NAVY,
            title_font_size=16,
            margin=dict(l=20, r=20, t=55, b=25)
        )

        st.plotly_chart(fig, use_container_width=True)

else:
    st.info("No platform performance records available for these filters.")


st.divider()


# =====================================================
# HOTEL PERFORMANCE
# =====================================================

st.markdown(
    '<div class="section-label">03 / HOTEL ANALYTICS</div>',
    unsafe_allow_html=True
)

st.header("Hotel Performance")

if not filtered_df.empty:

    hotel_ratings = (
        filtered_df.groupby("hotel")["rating"]
        .mean()
        .reset_index()
        .sort_values("rating", ascending=True)
    )

    fig = px.bar(
        hotel_ratings,
        x="rating",
        y="hotel",
        orientation="h",
        color="rating",
        text_auto=".2f",
        title="Average Guest Rating by Hotel",
        range_x=[0, 10],
        color_continuous_scale=["#DCE7ED", "#4C9995", "#263F60"]
    )

    fig.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white",
        font_color=NAVY,
        title_font_size=16,
        xaxis_title="Average Rating (out of 10)",
        yaxis_title="Hotel",
        margin=dict(l=20, r=20, t=55, b=35)
    )

    st.plotly_chart(fig, use_container_width=True)

else:
    st.info("No hotel performance records available.")


st.divider()


# =====================================================
# GUEST COMPLAINT INSIGHTS
# =====================================================

st.markdown(
    '<div class="section-label">04 / GUEST EXPERIENCE ANALYTICS</div>',
    unsafe_allow_html=True
)

st.header("Guest Complaint Insights")

if len(filtered_refined) > 0:

    available_complaint_columns = [
        col for col in complaint_columns
        if col in filtered_refined.columns
    ]

    if "has_complaint" in filtered_refined.columns:

        complaint_rate = (
            pd.to_numeric(
                filtered_refined["has_complaint"],
                errors="coerce"
            ).mean() * 100
        )

        st.metric(
            "Overall Complaint Rate",
            f"{complaint_rate:.2f}%"
        )

    if available_complaint_columns:

        category_counts = (
            filtered_refined[available_complaint_columns]
            .apply(pd.to_numeric, errors="coerce")
            .fillna(0)
            .sum()
            .sort_values(ascending=False)
            .reset_index()
        )

        category_counts.columns = [
            "Complaint Category",
            "Number of Reviews"
        ]

        category_counts = category_counts[
            category_counts["Number of Reviews"] > 0
        ]

        if not category_counts.empty:

            fig = px.bar(
                category_counts.sort_values(
                    "Number of Reviews",
                    ascending=True
                ),
                x="Number of Reviews",
                y="Complaint Category",
                orientation="h",
                color="Number of Reviews",
                text_auto=True,
                title="Most Common Guest Complaint Categories",
                color_continuous_scale=[
                    "#DCE7ED",
                    "#4C9995",
                    "#263F60"
                ]
            )

            fig.update_layout(
                plot_bgcolor="white",
                paper_bgcolor="white",
                font_color=NAVY,
                title_font_size=16,
                xaxis_title="Number of Reviews",
                yaxis_title="Complaint Category",
                margin=dict(l=20, r=20, t=55, b=30)
            )

            st.plotly_chart(fig, use_container_width=True)

        else:
            st.info("No complaint categories were identified for these filters.")

    else:
        st.warning("Complaint category columns were not found in the dataset.")

else:
    st.info("No complaint records available for the selected filters.")


st.divider()


# =====================================================
# MANAGEMENT RECOMMENDATIONS
# =====================================================

st.markdown(
    '<div class="section-label">05 / OPERATIONAL INTELLIGENCE</div>',
    unsafe_allow_html=True
)

st.header("Management Recommendations")

recommendations = {
    "Staff and Customer Service": (
        "Review guest service procedures, provide targeted employee "
        "training, and monitor service quality through guest feedback."
    ),

    "Location and Transportation": (
        "Improve communication about nearby transportation, directions, "
        "parking options, and access to local attractions."
    ),

    "Cleanliness": (
        "Strengthen housekeeping inspections, establish room-cleaning "
        "quality checks, and address recurring cleanliness concerns."
    ),

    "Breakfast and Food Quality": (
        "Evaluate breakfast quality, food freshness, replenishment "
        "procedures, and service during peak breakfast hours."
    ),

    "Maintenance and Facilities": (
        "Introduce regular preventive maintenance inspections and "
        "prioritize recurring equipment and facility issues."
    ),

    "Room Condition": (
        "Review room inspections, furniture condition, amenities, "
        "and maintenance procedures before guest arrivals."
    ),

    "Noise and Disturbance": (
        "Investigate noise complaints, review room assignments, "
        "and reinforce quiet-hour procedures."
    ),

    "Accessibility": (
        "Evaluate accessibility features, improve guest communication "
        "about available accommodations, and address access barriers."
    ),

    "Check-in and Check-out": (
        "Review front-desk processes, staffing levels, queue management, "
        "and procedures for faster guest arrivals and departures."
    )
}

if (
    len(filtered_refined) > 0
    and "available_complaint_columns" in locals()
    and available_complaint_columns
    and "category_counts" in locals()
    and not category_counts.empty
):

    top_recommendations = category_counts.head(3)

    st.markdown("""
    The following priorities are generated from the most frequently
    reported complaint categories in the currently selected data.
    """)
    
    for index, row in top_recommendations.reset_index(drop=True).iterrows():

        category = row["Complaint Category"]
        count = int(row["Number of Reviews"])

        priority = ["HIGH PRIORITY", "SECOND PRIORITY", "THIRD PRIORITY"][index]

        recommendation = recommendations.get(
            category,
            "Investigate recurring guest concerns and develop targeted "
            "operational improvements."
        )

        st.markdown(f"""
        <div class="recommendation-card">
            <div class="priority">{priority}</div>
            <h4>{category}</h4>
            <p><strong>{count:,} reported reviews</strong></p>
            <p>{recommendation}</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="insight-card">
        <strong>Management Insight</strong>
        <p>
        Prioritize the operational areas generating the highest volume
        of guest complaints. Monitor subsequent feedback to evaluate
        whether corrective actions improve guest satisfaction.
        </p>
    </div>
    """, unsafe_allow_html=True)

else:
    st.info(
        "Management recommendations will appear when complaint "
        "records are available for the selected filters."
    )


# =====================================================
# REPORT EXPORT
# =====================================================

st.divider()

st.markdown(
    '<div class="section-label">06 / REPORTING</div>',
    unsafe_allow_html=True
)

st.header("Download Reports")

st.markdown(
    "Export the currently filtered guest review records for "
    "additional analysis and reporting."
)

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇ Download Filtered Guest Reviews (CSV)",
    data=csv,
    file_name="guestpulse_reviews.csv",
    mime="text/csv"
)


# =====================================================
# FOOTER
# =====================================================

st.markdown("""
<hr>
<div style="
    text-align:center;
    padding:15px;
    color:#718096;
    font-size:12px;
">
    <strong style="color:#14243A;">GUESTPULSE</strong>
    &nbsp; | &nbsp; Hotel Intelligence & Guest Experience Analytics
    <br>
    Transforming guest feedback into actionable business insights.
</div>
""", unsafe_allow_html=True)
