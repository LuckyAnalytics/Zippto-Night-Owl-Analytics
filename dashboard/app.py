from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px

# =====================================================
# 1. PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="ZIPPTO | Night Owl Analytics",
    page_icon="🌙",
    layout="wide",
    initial_sidebar_state="expanded"
)

ROOT = Path(__file__).resolve().parent.parent
OUTPUTS = ROOT / "outputs"

PURPLE = "#A978BE"
PINK = "#DF88B0"
PEACH = "#EBAE8B"
MAUVE = "#B991CA"
DARK = "#30203D"


# =====================================================
# 2. CUSTOM CSS
# =====================================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background: #FBF8FD;
    color: #30203D;
}

/* Compact page spacing */
section.main > div {
    padding-top: 1rem;
    padding-bottom: 1rem;
}

/* Headings */
h1, h2, h3 {
    color: #30203D !important;
    font-weight: 800 !important;
}

h1 {
    font-size: 29px !important;
}

h2 {
    font-size: 22px !important;
}

h3 {
    font-size: 17px !important;
}

/* Hover on headings */
h1, h2, h3 {
    transition: color .2s ease;
}

h1:hover, h2:hover, h3:hover {
    color: #A45CBA !important;
}

/* Main text */
.stApp p,
.stApp label,
.stApp [data-testid="stCaptionContainer"] {
    color: #51415D;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #32133F;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
    color: #E8D8F2 !important;
}

/* Sidebar dropdown */
[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background: #FFFFFF !important;
    border: 1px solid #DCC5E8 !important;
}

[data-testid="stSidebar"] [data-baseweb="select"] div,
[data-testid="stSidebar"] [data-baseweb="select"] input {
    color: #30203D !important;
    -webkit-text-fill-color: #30203D !important;
}

/* Sidebar radio */
[data-testid="stSidebar"] [role="radiogroup"] label {
    color: #FFFFFF !important;
}

/* KPI cards */
[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E7D9ED;
    border-radius: 14px;
    padding: 11px 13px !important;
    min-height: 82px;
    box-shadow: 0 3px 10px rgba(48,32,61,.05);
    transition: all .25s ease;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-4px);
    border-color: #C18ACD;
    box-shadow: 0 7px 18px rgba(120,75,145,.15);
}

[data-testid="stMetricLabel"] {
    color: #685773 !important;
    font-size: 12px !important;
    font-weight: 650 !important;
}

[data-testid="stMetricValue"] {
    color: #30203D !important;
    font-size: 21px !important;
    font-weight: 800 !important;
}

/* Charts */
[data-testid="stPlotlyChart"] {
    background: #FFFFFF;
    border-radius: 13px;
    padding: 4px;
}

/* Expanders */
[data-testid="stExpander"] {
    background: #FFFFFF !important;
    border: 1px solid #E7C6DC !important;
    border-left: 5px solid #D987B3 !important;
    border-radius: 13px !important;
    margin-top: 10px !important;
    margin-bottom: 10px !important;
    box-shadow: 0 3px 12px rgba(80,35,80,.06);
    transition: all .25s ease;
}

[data-testid="stExpander"]:hover {
    background: #FCECF5 !important;
    border-color: #D987B3 !important;
    box-shadow: 0 7px 18px rgba(180,95,145,.18);
    transform: translateY(-2px);
}

[data-testid="stExpander"] summary {
    padding: 14px 17px !important;
    cursor: pointer !important;
    color: #38213F !important;
    font-size: 14px !important;
    font-weight: 750 !important;
}

[data-testid="stExpander"] summary p {
    color: #38213F !important;
    font-weight: 750 !important;
}

[data-testid="stExpander"] summary:hover p {
    color: #B34E87 !important;
}

[data-testid="stExpander"] summary svg {
    color: #B34E87 !important;
}

/* Expandable content */
[data-testid="stExpander"] [data-testid="stExpanderDetails"] {
    background: #FFFFFF !important;
    padding: 14px !important;
    border-top: 1px solid #F0DCE8 !important;
}

/* Alerts - General */
[data-testid="stAlert"] p,
[data-testid="stAlert"] span {
    color: #C2B0B8 !important;
    font-weight: 600 !important;
}

/* Available Status - Fresh Leaf Green */
div[data-testid="stAlertContainer"]:has([data-testid="stAlertContentSuccess"]) {
    background-color: #CCF4D0 !important;
    border: 1px solid #A9E6B0 !important;
    border-radius: 8px !important;
}

div[data-testid="stAlertContentSuccess"] p {
    color: #237A35 !important;
    font-weight: 600 !important;
}

/* Buttons */
.stButton button {
    background: #EADCF2;
    color: #30203D;
    border: 1px solid #D4B9E2;
    border-radius: 9px;
    font-weight: 650;
}

.stButton button:hover {
    background: #DCC3E9;
    color: #30203D;
}

/* Tables */
[data-testid="stDataFrame"] {
    background: #FFFFFF;
}

/* Divider */
hr {
    border-color: #E7D9ED;
}

</style>
""", unsafe_allow_html=True)



# =====================================================
# 3. LOAD CSV FILES
# =====================================================

@st.cache_data
def load_data():

    files = {
        "kpi": "final_dashboard.csv",
        "city": "city_economics.csv",
        "hourly": "hourly_economics.csv",
        "experiment": "experiment_summary.csv",
        "weekly": "weekly_experiment_results.csv",
        "answers": "final_answers.csv",
        "quality": "data_quality_report.csv"
    }

    result = {}

    for key, filename in files.items():

        path = OUTPUTS / filename

        if not path.exists():
            raise FileNotFoundError(
                f"File missing: {path}"
            )

        result[key] = pd.read_csv(path)

    return result


try:
    data = load_data()

except Exception as error:
    st.error(f"Unable to load project data: {error}")
    st.stop()


# =====================================================
# 4. HELPER FUNCTIONS
# =====================================================

def get_metric(metric_name):

    df = data["kpi"]

    match = df[
        df["Metric"].astype(str).str.strip().str.lower()
        == metric_name.lower()
    ]

    if match.empty:
        return "Not Available"

    return match["Value"].iloc[0]


def chart_layout(height=300):

    return dict(
        height=height,
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(
            family="Arial",
            size=12,
            color=DARK
        ),
        margin=dict(
            l=45,
            r=20,
            t=30,
            b=45
        ),
        xaxis=dict(
            showgrid=False,
            tickfont=dict(color=DARK, size=11),
            title_font=dict(color=DARK, size=12)
        ),
        yaxis=dict(
            showgrid=True,
            gridcolor="#E9E0ED",
            tickfont=dict(color=DARK, size=11),
            title_font=dict(color=DARK, size=12)
        ),
        legend=dict(
            font=dict(color=DARK, size=11)
        )
    )


# =====================================================
# 5. SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown(
        "<div style='font-size:36px;font-weight:900;"
        "color:#FFFFFF;letter-spacing:2px;'>🌙 ZIPPTO</div>",
        unsafe_allow_html=True
    )

    st.caption("A N A L Y T I C S   P L A T F O R M")

    st.divider()

    st.markdown("### Zippto Night Owl")
    st.caption("Business Intelligence Dashboard")

    st.divider()

    st.markdown("### DASHBOARD FILTERS")

    cities = sorted(
        data["city"]["city"].dropna().unique().tolist()
    )

    selected_city = st.selectbox(
        "Select City",
        ["All Cities"] + cities
    )

    selected_period = st.selectbox(
        "Select Period",
        ["All", "Day", "Night"]
    )

    st.divider()

    st.markdown("### NAVIGATION")

    page = st.radio(
        "Choose Section",
        [
            "Dashboard Overview",
            "Data Modeling",
            "Settings"
        ],
        label_visibility="collapsed"
    )


# =====================================================
# 6. FILTER DATA
# =====================================================

city_data = data["city"].copy()

if selected_city != "All Cities":
    city_data = city_data[
        city_data["city"] == selected_city
    ]

if selected_period != "All":
    city_data = city_data[
        city_data["period"] == selected_period
    ]


# =====================================================
# 7. DATA MODELING
# =====================================================

if page == "Data Modeling":

    st.title("Data Modeling")
    st.caption("Business metric definitions and calculations")

    definitions = pd.DataFrame({
        "Metric": [
            "Night Orders",
            "Day Orders",
            "Net Revenue",
            "Contribution Margin",
            "CM per Order",
            "Average Order Value",
            "On-Time Delivery",
            "Night Repeat Rate"
        ],
        "Calculation": [
            "Orders between 00:00 and 04:00 IST",
            "Orders outside 00:00–04:00 IST",
            "22% × (GMV - Discount) + Delivery Fee",
            "Net Revenue - Rider - Packaging - Store Costs",
            "Total Contribution Margin / Total Orders",
            "Total GMV / Total Orders",
            "Orders delivered within promised minutes",
            "Repeat Night Customers / Total Night Customers"
        ]
    })

    st.dataframe(
        definitions,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Project Information")
    st.write("Night Period: 00:00–04:00 IST")
    st.write("Launch Date: 28 September 2026")
    st.write("Source: Project CSV datasets")


# =====================================================
# 8. SETTINGS
# =====================================================

elif page == "Settings":

    st.title("Settings")
    st.caption("Project information and output file status")

    st.write("Project: Zippto Night Owl Analytics")
    st.write("Dashboard Theme: Pastel")
    st.write("Data Source: Project CSV Outputs")

    st.divider()

    st.subheader("Output File Status")

    filenames = [
        "final_dashboard.csv",
        "city_economics.csv",
        "hourly_economics.csv",
        "experiment_summary.csv",
        "weekly_experiment_results.csv",
        "final_answers.csv",
        "data_quality_report.csv"
    ]

    for filename in filenames:

        if (OUTPUTS / filename).exists():
            st.success(f"{filename} — Available")
        else:
            st.error(f"{filename} — Missing")


# =====================================================
# 9. DASHBOARD OVERVIEW
# =====================================================

else:

    st.title("🌙 Zippto Night Owl Analytics")

    st.caption(
        "Business Performance | Night Operations | Unit Economics"
    )

    st.divider()

    # KPI CARDS
    st.header("Business Overview")

    k1, k2, k3, k4 = st.columns(4)

    with k1:
        st.metric(
            "Total Delivered Orders",
            get_metric("Total Delivered Orders")
        )

    with k2:
        st.metric(
            "Net GMV",
            get_metric("Net GMV")
        )

    with k3:
        st.metric(
            "CM per Order",
            get_metric("CM per Order")
        )

    with k4:
        st.metric(
            "Night Order Share",
            get_metric("Night Order Share")
        )

    # CITY AND DAY/NIGHT CHARTS
    left, right = st.columns(2)

    with left:

        st.subheader("City-wise Order Performance")

        if not city_data.empty:

            city_chart = (
                city_data.groupby("city", as_index=False)
                ["total_orders"].sum()
                .sort_values("total_orders", ascending=False)
            )

            fig = px.bar(
                city_chart,
                x="city",
                y="total_orders",
                color="city",
                text="total_orders",
                color_discrete_sequence=[
                    PURPLE, PINK, PEACH, MAUVE
                ]
            )

            fig.update_traces(
                texttemplate="%{text:,.0f}",
                textposition="outside",
                cliponaxis=False
            )

            fig.update_layout(
                **chart_layout(),
                showlegend=False,
                xaxis_title="City",
                yaxis_title="Total Orders"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:
            st.info("No city data for this selection.")

    with right:

        st.subheader("Day vs Night Profitability")

        comparison = data["city"].copy()

        if selected_city != "All Cities":
            comparison = comparison[
                comparison["city"] == selected_city
            ]

        comparison = comparison.groupby(
            "period",
            as_index=False
        ).agg(
            total_orders=("total_orders", "sum"),
            total_cm=("total_contribution_margin", "sum")
        )

        if not comparison.empty:

            comparison["cm_per_order"] = (
                comparison["total_cm"] /
                comparison["total_orders"]
            )

            fig = px.bar(
                comparison,
                x="period",
                y="cm_per_order",
                color="period",
                text="cm_per_order",
                color_discrete_map={
                    "Day": PURPLE,
                    "Night": PINK
                }
            )

            fig.update_traces(
                texttemplate="₹%{text:.2f}",
                textposition="outside",
                cliponaxis=False
            )

            fig.update_layout(
                **chart_layout(),
                showlegend=False,
                xaxis_title="Period",
                yaxis_title="CM per Order (₹)"
            )

            fig.add_hline(
                y=0,
                line_dash="dash",
                line_color="#777777"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    # HOURLY AND CITY NIGHT PROFITABILITY
    left, right = st.columns(2)

    with left:

        st.subheader("Hourly Profitability")

        hourly = data["hourly"].copy()

        if selected_period == "Night":
            hourly = hourly[
                hourly["hour"].between(0, 3)
            ]

        elif selected_period == "Day":
            hourly = hourly[
                ~hourly["hour"].between(0, 3)
            ]

        if not hourly.empty:

            fig = px.line(
                hourly,
                x="hour",
                y="cm_per_order",
                markers=True
            )

            fig.update_traces(
                line=dict(color=PURPLE, width=3),
                marker=dict(color=PINK, size=7)
            )

            fig.update_layout(
                **chart_layout(),
                xaxis_title="Hour (IST)",
                yaxis_title="CM per Order (₹)"
            )

            fig.add_hline(
                y=0,
                line_dash="dash",
                line_color="#777777"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    with right:

        st.subheader("Night Profitability by City")

        night_city = data["city"].copy()

        night_city = night_city[
            night_city["period"] == "Night"
        ]

        if selected_city != "All Cities":
            night_city = night_city[
                night_city["city"] == selected_city
            ]

        if not night_city.empty:

            night_city = night_city.sort_values(
                "cm_per_order"
            )

            fig = px.bar(
                night_city,
                x="city",
                y="cm_per_order",
                color="city",
                text="cm_per_order",
                color_discrete_sequence=[
                    PURPLE, PINK, PEACH, MAUVE
                ]
            )

            fig.update_traces(
                texttemplate="₹%{text:.2f}",
                textposition="outside",
                cliponaxis=False
            )

            fig.update_layout(
                **chart_layout(),
                showlegend=False,
                xaxis_title="City",
                yaxis_title="Night CM per Order (₹)"
            )

            fig.add_hline(
                y=0,
                line_dash="dash",
                line_color="#777777"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    st.divider()

    # EXPERIMENT ANALYSIS
    st.header("Free Delivery Experiment Analysis")

    experiment = data["experiment"].copy()

    control = experiment[
        experiment["experiment_group"] == "control"
    ]

    free_delivery = experiment[
        experiment["experiment_group"] == "free_delivery"
    ]

    if not control.empty and not free_delivery.empty:

        control_row = control.iloc[0]
        free_row = free_delivery.iloc[0]

        a, b, c, d = st.columns(4)

        a.metric(
            "Control Orders / User",
            f"{control_row['orders_per_user']:.3f}"
        )

        b.metric(
            "Free Delivery Orders / User",
            f"{free_row['orders_per_user']:.3f}"
        )

        c.metric(
            "Control CM / Order",
            f"₹{control_row['cm_per_order']:.2f}"
        )

        d.metric(
            "Free Delivery CM / Order",
            f"₹{free_row['cm_per_order']:.2f}"
        )

        lift = (
            free_row["orders_per_user"] /
            control_row["orders_per_user"] - 1
        ) * 100

        st.info(
            f"Free delivery group had {lift:.2f}% higher "
            "night orders per assigned user. "
            "However, contribution margin per order was lower."
        )

    # WEEKLY EXPERIMENT CHART
    st.subheader("Weekly Experiment Performance")

    weekly = data["weekly"].copy()

    if not weekly.empty:

        fig = px.line(
            weekly,
            x="week",
            y="orders_per_user",
            color="experiment_group",
            markers=True,
            color_discrete_map={
                "control": PURPLE,
                "free_delivery": PINK
            }
        )

        fig.update_traces(
            line_width=3,
            marker_size=7
        )

        fig.update_layout(
            **chart_layout(320),
            xaxis_title="Week",
            yaxis_title="Orders per Assigned User"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.divider()

    # CITY ECONOMICS
    st.header("City Economics Details")

    if not city_data.empty:

        table = city_data[[
            "city",
            "period",
            "total_orders",
            "total_net_revenue",
            "total_cost",
            "total_contribution_margin",
            "cm_per_order"
        ]].copy()

        table.columns = [
            "City",
            "Period",
            "Orders",
            "Net Revenue",
            "Total Cost",
            "Contribution Margin",
            "CM per Order"
        ]

        st.dataframe(
            table.style.format({
                "Orders": "{:,.0f}",
                "Net Revenue": "₹{:,.2f}",
                "Total Cost": "₹{:,.2f}",
                "Contribution Margin": "₹{:,.2f}",
                "CM per Order": "₹{:,.2f}"
            }),
            use_container_width=True,
            hide_index=True
        )

    st.divider()

    # MORE INSIGHTS
    st.markdown("### EXPLORE MORE PROJECT INSIGHTS")
    st.caption(
        "Click either section below to open its detailed report."
    )

    with st.expander(
        "📊  EXPLORE 12 BUSINESS QUESTION ANSWERS  →"
    ):

        st.markdown(
            "**12 key business questions with their analysis and answers.**"
        )

        st.dataframe(
            data["answers"],
            use_container_width=True,
            hide_index=True
        )

    with st.expander(
        "🔍  EXPLORE DATA QUALITY REPORT  →"
    ):

        st.markdown(
            "**Data cleaning, duplicate removal and validation results.**"
        )

        st.dataframe(
            data["quality"],
            use_container_width=True,
            hide_index=True
        )


# =====================================================
# 10. FOOTER
# =====================================================

st.divider()

st.markdown(
    "<div style='text-align:center;color:#685773;"
    "font-size:12px;font-weight:650;'>"
    "ZIPPTO ANALYTICS | NIGHT OWL BUSINESS INTELLIGENCE"
    "<br>Data-driven insights for smarter business decisions"
    "</div>",
    unsafe_allow_html=True
)
