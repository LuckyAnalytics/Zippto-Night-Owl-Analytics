"""Zippto Night Owl Analytics. Run with: python -m streamlit run app.py"""
from pathlib import Path
from html import escape
import textwrap

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Zippto Night Owl Analytics", page_icon="🦉",
                   layout="wide", initial_sidebar_state="expanded")

FILES = ("final_dashboard", "city_economics", "hourly_economics",
         "experiment_summary", "weekly_experiment_results",
         "data_quality_report", "final_answers")
BASE = Path(__file__).resolve().parent
# Support the bundled data folder and the project layout with sibling outputs.
DATA = next((p for p in (BASE / "data", BASE.parent / "outputs")
             if all((p / f"{name}.csv").is_file() for name in FILES)), BASE / "data")

INK = "#302149"
MUTED = "#594b70"
PURPLE = "#7652ca"
PINK = "#bc5088"
TEAL = "#267f78"
BLUE = "#476fb4"
PASTELS = ("#eee4ff", "#e0f3ef", "#e2edff", "#fff0db", "#f9e2ee")


def html(content):
    st.markdown(content, unsafe_allow_html=True)


html(textwrap.dedent("""
<style>
:root {color-scheme:light}
.stApp, [data-testid="stAppViewContainer"] {background:#f7f4fc !important; color:#302149 !important}
[data-testid="stHeader"] {background:#f7f4fce8 !important}
[data-testid="stSidebar"], [data-testid="stSidebarContent"] {background:#eae1fa !important; color:#302149 !important}
[data-testid="stSidebarUserContent"] {padding-top:1rem !important}
.block-container {max-width:1600px; padding-top:2.6rem; padding-bottom:2.5rem}
[data-testid="stMarkdownContainer"], [data-testid="stMarkdownContainer"] p,
[data-testid="stWidgetLabel"], [data-testid="stWidgetLabel"] p,
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p,
[data-testid="stRadio"] label, [data-testid="stMultiSelect"] label,
h1,h2,h3,h4 {color:#302149 !important}
[data-testid="stCaptionContainer"] p {color:#594b70 !important}
[data-testid="stSidebar"] [role="radiogroup"] {gap:4px}
[data-testid="stSidebar"] [role="radiogroup"] label {
  padding:9px 11px; border-radius:11px; color:#453163 !important}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
  background:#d8c6fa; box-shadow:inset 3px 0 #7652ca}
[data-testid="stSidebar"] [role="radiogroup"] label > div:first-child {display:none}
[data-testid="stRadio"] label p {color:#392551 !important}
[data-baseweb="select"] > div, [data-baseweb="input"],
[data-baseweb="textarea"], [data-baseweb="select"] input,
[data-baseweb="input"] input {
  background:#fffcff !important; color:#302149 !important; border-color:#cbb9e7 !important}
[data-baseweb="select"] * {color:#302149 !important}
[data-baseweb="popover"], [data-baseweb="menu"], [role="listbox"], [role="option"] {
  background:#fffcff !important; color:#302149 !important}
[role="option"]:hover, [role="option"][aria-selected="true"] {background:#e9ddff !important}
[data-testid="stExpander"] details, [data-testid="stExpander"] summary {
  background:#f0e9fc !important; color:#302149 !important; border-color:#d4c4ec !important}
[data-testid="stDownloadButton"] button, [data-testid="stButton"] button {
  background:#e2d4ff !important; color:#382064 !important; border:1px solid #bca2ed !important;
  border-radius:12px !important; font-weight:650}
[data-testid="stDownloadButton"] button *, [data-testid="stButton"] button * {color:#382064 !important}
[data-testid="stDownloadButton"] button:hover {background:#d5c1ff !important}
[data-testid="stVerticalBlockBorderWrapper"] {
  background:#fffcff !important; border:1px solid #ded1ef !important; border-radius:18px !important}
.brand {display:flex; align-items:center; gap:11px; padding:3px 0 13px; border-bottom:1px solid #cfbde9}
.brand-icon {width:44px; height:44px; display:grid; place-items:center; border-radius:14px;
  background:linear-gradient(145deg,#a881ef,#6740ba); color:white; font-size:25px}
.brand-name {font-size:1.85rem; font-weight:850; letter-spacing:-.07em; line-height:1; color:#492780}
.brand-sub {font-size:.62rem; font-weight:750; letter-spacing:.09em; color:#594477; margin-top:5px}
.hero {position:relative; overflow:hidden; padding:20px 24px; border-radius:22px;
  background:linear-gradient(110deg,#e6d8ff,#d9c5fc 65%,#cce9e4); border:1px solid #cbb6eb}
.hero-copy {position:relative; z-index:1; max-width:80%}
.hero h1 {font-size:clamp(1.55rem,2.7vw,2.6rem); margin:5px 0; line-height:1.2; letter-spacing:-.045em}
.hero p {margin:5px 0 10px; color:#514164 !important}
.eyebrow {font-size:.71rem; font-weight:750; letter-spacing:.12em; color:#5a3c8d}
.pill {display:inline-block; background:#f8f0ff; color:#50347e; border:1px solid #bea6df;
  padding:4px 10px; border-radius:20px; font-size:.75rem; font-weight:650}
.moon {position:absolute; width:95px; height:95px; right:5%; top:50%; transform:translateY(-50%);
  border-radius:50%; background:#b49bea; box-shadow:0 0 0 12px #c7b2f2,0 0 0 24px #d3c1f5}
.moon:after {content:""; position:absolute; width:65px; height:65px; left:14px; top:12px;
  border-radius:50%; background:#f5eaff; box-shadow:inset -10px -6px #d9c6f8}
.section {font-size:.75rem; font-weight:800; letter-spacing:.12em; color:#5e428d; margin:4px 0}
.metric {height:100%; min-height:85px; border-radius:16px; padding:12px 15px; border:1px solid #d9ccec}
.metric .label, .mini .label {font-size:.81rem; font-weight:650; color:#514267}
.metric .value {font-size:clamp(1.15rem,1.9vw,1.9rem); font-weight:800; color:#342052; letter-spacing:-.04em}
.mini {padding:10px 12px; border-radius:13px; background:#eee5fc; border:1px solid #d8c8ef}
.mini strong {display:block; color:#392257; font-size:1.2rem}
.metric, .mini, .city-card {transition:transform .2s ease,box-shadow .2s ease}
.metric:hover, .mini:hover, .city-card:hover {transform:translateY(-2px); box-shadow:0 6px 16px #55338625}
.chart-heading {font-size:1.18rem; font-weight:750; color:#302149; margin:0; min-height:2rem}
.chart-caption {font-size:.8rem; color:#594b70; min-height:1.4rem}
.city-grid {display:grid; grid-template-columns:repeat(auto-fill,minmax(min(230px,100%),1fr)); gap:10px}
.city-card {border:1px solid #d7c9ec; border-radius:16px; padding:12px; background:#f0e8fc}
.city-card h3 {font-size:1.1rem; margin:0 0 8px}
.city-stats {display:flex; gap:8px; margin-bottom:8px}
.city-stats > div {flex:1; padding:7px; background:#e1d5f6; border-radius:9px; color:#35224e}
.city-stats small {display:block; color:#514267}
.period-row {display:flex; justify-content:space-between; font-size:.8rem; color:#443455; margin:5px 0 2px}
.track {height:6px; position:relative; background:#ded4ec; border-radius:5px}
.track:after {content:""; position:absolute; left:50%; top:-2px; height:10px; width:1px; background:#77628d}
.fill {position:absolute; height:100%; border-radius:5px}
.table-wrap {overflow:auto; max-height:440px; border:1px solid #d9ccea; border-radius:13px; background:white}
.data-table {border-collapse:collapse; width:100%; font-size:.87rem; color:#302149 !important}
.data-table th {background:#e7dcf9 !important; color:#392653 !important; text-align:left;
  position:sticky; top:0; padding:10px 12px; white-space:nowrap}
.data-table td {padding:9px 12px; color:#302149 !important; border-top:1px solid #eee6f6; vertical-align:top}
.data-table tr:nth-child(even) {background:#f7f2ff}
@media(max-width:900px) {
  .block-container {padding-left:1rem; padding-right:1rem}
  .hero-copy {max-width:92%} .moon {opacity:.35; right:-25px}
}
@media(prefers-reduced-motion:reduce) {
  .metric,.mini,.city-card {transition:none; transform:none !important}
}
</style>
"""))

missing = [f"{name}.csv" for name in FILES if not (DATA / f"{name}.csv").is_file()]
if missing:
    st.error("Place these CSV files in the dashboard data folder: " + ", ".join(missing))
    st.stop()
try:
    data = {name: pd.read_csv(DATA / f"{name}.csv") for name in FILES}
except (OSError, pd.errors.ParserError, pd.errors.EmptyDataError) as exc:
    st.error(f"Could not read dashboard data. {exc}")
    st.stop()

required = {
    "final_dashboard": ["Metric", "Value"],
    "city_economics": ["city", "period", "total_orders", "total_contribution_margin"],
    "hourly_economics": ["hour", "total_orders", "total_contribution_margin"],
    "experiment_summary": ["experiment_group"],
    "weekly_experiment_results": ["week", "experiment_group", "orders_per_user"],
    "final_answers": ["Question", "Business Question", "Answer"],
}
for name, columns in required.items():
    absent = [col for col in columns if col not in data[name].columns]
    if absent:
        st.error(f"{name}.csv is missing columns: {', '.join(absent)}")
        st.stop()

dashboard = dict(zip(data["final_dashboard"]["Metric"], data["final_dashboard"]["Value"]))
city = data["city_economics"].copy()
hourly = data["hourly_economics"].sort_values("hour").copy()
weekly = data["weekly_experiment_results"].sort_values("week")
experiment = data["experiment_summary"].copy()
answers = data["final_answers"]
quality = data["data_quality_report"]


def add_average(frame, numerator, denominator):
    """Use the supplied value or calculate it from totals when available."""
    if "cm_per_order" not in frame:
        if numerator in frame and denominator in frame:
            n = pd.to_numeric(frame[numerator], errors="coerce")
            d = pd.to_numeric(frame[denominator], errors="coerce").replace(0, float("nan"))
            frame["cm_per_order"] = n / d
        else:
            frame["cm_per_order"] = float("nan")
    else:
        frame["cm_per_order"] = pd.to_numeric(frame["cm_per_order"], errors="coerce")


add_average(city, "total_contribution_margin", "total_orders")
add_average(hourly, "total_contribution_margin", "total_orders")
add_average(experiment, "total_margin", "total_night_orders")


def money(value):
    if pd.isna(value):
        return "Unavailable"
    return f"{'−' if value < 0 else ''}₹{abs(value):,.2f}"


def metric(label, value, color=PASTELS[0]):
    html(f'<div class="metric" style="background:{color}"><div class="label">{escape(str(label))}</div>'
         f'<div class="value">{escape(str(value))}</div></div>')


def mini(label, value):
    html(f'<div class="mini"><div class="label">{escape(str(label))}</div>'
         f'<strong>{escape(str(value))}</strong></div>')


def section(label):
    html(f'<div class="section">{escape(label)}</div>')


def table(frame):
    # HTML tables retain the light palette in every Streamlit theme.
    formatted = frame.copy()
    for col in formatted.select_dtypes(include="number").columns:
        formatted[col] = formatted[col].map(
            lambda v: "—" if pd.isna(v) else f"{v:,.2f}".rstrip("0").rstrip("."))
    markup = formatted.to_html(index=False, escape=True, border=0, classes="data-table")
    html(f'<div class="table-wrap">{markup}</div>')


def chart_style(fig, y_title=""):
    fig.update_layout(
        template="plotly_white", autosize=True, height=300,
        paper_bgcolor="#fffcff", plot_bgcolor="#fffcff",
        font=dict(family="Arial, sans-serif", size=12, color=INK),
        margin=dict(l=12, r=14, t=34, b=40),
        legend=dict(orientation="h", x=0, y=1.12, font=dict(color=INK)),
        yaxis_title=y_title, hoverlabel=dict(bgcolor="#ffffff", font_color=INK),
        colorway=[PURPLE, TEAL, PINK, BLUE])
    fig.update_xaxes(showgrid=False, automargin=True, tickfont=dict(color=INK),
                     title_font=dict(color=INK))
    fig.update_yaxes(gridcolor="#e7e0ef", zeroline=True, zerolinecolor="#82718e",
                     automargin=True, tickfont=dict(color=INK), title_font=dict(color=INK))
    return fig


def plot(fig):
    st.plotly_chart(fig, use_container_width=True, theme=None,
                    config={"responsive": True, "displayModeBar": False})


def heading(title, caption=""):
    html(f'<div class="chart-heading">{escape(title)}</div>'
         f'<div class="chart-caption">{escape(caption)}</div>')


def city_plot(frame, column):
    fig = go.Figure()
    fmt = "%{y:,.0f}" if column == "total_orders" else "₹%{y:,.2f}"
    for period, color in (("Day", PURPLE), ("Night", PINK)):
        part = frame[frame.period == period]
        fig.add_bar(x=part.city, y=part[column], name=period, marker_color=color,
                    hovertemplate="%{x}<br>" + fmt + "<extra>%{fullData.name}</extra>")
    fig.update_layout(barmode="group")
    return chart_style(fig)


def period_plot(frame):
    p = frame.groupby("period", as_index=False)[["total_orders", "total_contribution_margin"]].sum()
    p["average"] = p.total_contribution_margin / p.total_orders.replace(0, float("nan"))
    fig = go.Figure(go.Bar(x=p.period, y=p.average,
                           marker_color=[TEAL if v >= 0 else PINK for v in p.average],
                           text=[money(v) for v in p.average], textposition="auto",
                           textfont=dict(color=INK), insidetextfont=dict(color="white"),
                           hovertemplate="%{x}<br>₹%{y:,.2f}<extra></extra>"))
    return chart_style(fig, "CM / order (₹)")


def hour_plot(frame, column):
    fmt = "%{y:,.0f}" if column == "total_orders" else "₹%{y:,.2f}"
    fig = go.Figure(go.Bar(x=frame.hour, y=frame[column],
                           marker_color=[PINK if h < 4 else PURPLE for h in frame.hour],
                           hovertemplate="Hour %{x}:00<br>" + fmt + "<extra></extra>"))
    fig.update_xaxes(dtick=3, title="Hour (IST)")
    return chart_style(fig)


def week_plot(frame):
    fig = go.Figure()
    for group, part in frame.groupby("experiment_group"):
        fig.add_scatter(x=part.week, y=part.orders_per_user, mode="lines+markers",
                        name=str(group).replace("_", " ").title(),
                        line=dict(color=PURPLE if group == "free_delivery" else TEAL, width=3),
                        hovertemplate="Week %{x}<br>%{y:.3f} orders/user<extra>%{fullData.name}</extra>")
    fig.update_xaxes(dtick=1, title="Week")
    return chart_style(fig, "Night orders / user")


def city_cards(frame):
    scale = max(float(frame.cm_per_order.abs().max()) if frame.cm_per_order.notna().any() else 0, 1)
    cards = []
    for name, rows in frame.groupby("city"):
        orders = rows.total_orders.sum()
        avg = rows.total_contribution_margin.sum() / orders if orders else float("nan")
        bars = []
        for _, row in rows.sort_values("period").iterrows():
            v = row.cm_per_order
            width = min(abs(v) / scale * 48, 48) if pd.notna(v) else 0
            side = "right:50%" if pd.notna(v) and v < 0 else "left:50%"
            color = PINK if pd.notna(v) and v < 0 else PURPLE
            bars.append(f'<div class="period-row"><span>{escape(str(row.period))}</span><b>{money(v)}</b></div>'
                        f'<div class="track"><span class="fill" style="{side};width:{width:.2f}%;background:{color}"></span></div>')
        cards.append(f'<article class="city-card"><h3>{escape(str(name))}</h3>'
                     f'<div class="city-stats"><div><small>Orders</small><b>{int(orders):,}</b></div>'
                     f'<div><small>CM / order</small><b>{money(avg)}</b></div></div>'
                     f'{"".join(bars)}</article>')
    html(f'<div class="city-grid">{"".join(cards)}</div>')


with st.sidebar:
    html('<div class="brand"><div class="brand-icon" aria-hidden="true">🦉</div>'
         '<div><div class="brand-name">zippto</div><div class="brand-sub">NIGHT OWL ANALYTICS</div></div></div>')
    st.caption("WORKSPACE")
    page = st.radio("Navigate", ["Overview", "City Economics", "Hourly Analysis",
                                "Experiment Analysis", "Data Quality", "Business Questions"],
                    label_visibility="collapsed")
    st.divider()
    st.caption("Night window")
    st.caption("00:00–04:00 IST")
    st.caption("Prepared CSV data")

html('<div class="hero"><div class="hero-copy">'
     f'<div class="eyebrow">ANALYTICS / {escape(page.upper())}</div>'
     '<h1>Zippto Night Owl Analytics</h1>'
     '<p>Late night orders, unit economics and customer experiments</p>'
     '<span class="pill">◷ &nbsp; 00:00–04:00 IST</span></div>'
     '<div class="moon" aria-hidden="true"></div></div>')

METRICS = {"Contribution margin": "total_contribution_margin",
           "CM per order": "cm_per_order", "Orders": "total_orders"}

if page == "Overview":
    section("01 / PERFORMANCE AT A GLANCE")
    primary = [("Delivered Orders", "Total Delivered Orders"), ("Total GMV", "Total GMV"),
               ("Net GMV", "Net GMV"), ("Overall AOV", "Overall AOV")]
    for col, (label, key), color in zip(st.columns(4), primary, PASTELS):
        with col:
            metric(label, dashboard.get(key, "Unavailable"), color)
    secondary = [("Contribution Margin", "Contribution Margin"), ("CM per Order", "CM per Order"),
                 ("Night Order Share", "Night Order Share"), ("On-Time Delivery", "On-Time Delivery")]
    for col, (label, key) in zip(st.columns(4), secondary):
        with col:
            mini(label, dashboard.get(key, "Unavailable"))
    section("02 / UNIT ECONOMICS")
    a, b = st.columns(2)
    with a:
        scope = st.selectbox("City scope", ["All cities", *sorted(city.city.unique())], key="ov_city")
    with b:
        metric_name = st.selectbox("City metric", list(METRICS), key="ov_metric")
    cv = city if scope == "All cities" else city[city.city == scope]
    a, b = st.columns(2)
    with a, st.container(border=True):
        heading("City comparison", f"{metric_name} · {scope}")
        plot(city_plot(cv, METRICS[metric_name]))
    with b, st.container(border=True):
        heading("Day vs Night", f"CM per order · {scope}")
        plot(period_plot(cv))
    section("03 / HOURS &amp; EXPERIMENT".replace("&amp;", "&"))
    a, b, c = st.columns(3)
    with a:
        hm = st.selectbox("Hourly metric", list(METRICS), key="ov_hour")
    with b:
        window = st.selectbox("Time window", ["All hours", "Night", "Day"], key="ov_window")
    with c:
        group = st.selectbox("Experiment groups", ["Both groups", "Control", "Free delivery"], key="ov_group")
    hv = hourly if window == "All hours" else hourly[hourly.hour < 4] if window == "Night" else hourly[hourly.hour >= 4]
    gv = weekly if group == "Both groups" else weekly[weekly.experiment_group == group.lower().replace(" ", "_")]
    a, b = st.columns(2)
    with a, st.container(border=True):
        heading("Hourly analysis", "All cities · IST")
        plot(hour_plot(hv, METRICS[hm]))
    with b, st.container(border=True):
        heading("Free delivery experiment", "Weekly night orders per user")
        plot(week_plot(gv))
    section("04 / DECISION SNAPSHOT")
    with st.container(border=True):
        heading("City ranking", "Weighted CM per order")
        ranking = city.groupby("city", as_index=False)[["total_orders", "total_contribution_margin"]].sum()
        ranking["CM / order"] = ranking.total_contribution_margin / ranking.total_orders.replace(0, float("nan"))
        ranking["CM / order"] = ranking["CM / order"].map(money)
        table(ranking[["city", "CM / order"]])
    with st.expander("Business questions quick view"):
        table(answers.head(3))

elif page == "City Economics":
    st.header(page)
    a, b = st.columns(2)
    with a:
        selected_city = st.selectbox("Select city", ["All cities", *sorted(city.city.unique())])
    with b:
        period = st.selectbox("Select period", ["All periods", *sorted(city.period.unique())])
    part = city if selected_city == "All cities" else city[city.city == selected_city]
    if period != "All periods":
        part = part[part.period == period]
    if part.empty:
        st.info("No rows for this selection.")
    else:
        city_cards(part)
        st.caption("Purple is positive CM. Pink is negative CM. Bars share a zero line.")
        with st.expander("Explore chart and city data"):
            heading("CM per order by period")
            plot(city_plot(part, "cm_per_order"))
            table(part)

elif page == "Hourly Analysis":
    st.header(page)
    st.caption("Hourly aggregates in IST. Missing hours are not estimated.")
    a, b = st.columns(2)
    with a:
        window = st.selectbox("Time window", ["All hours", "Night", "Day"])
    with b:
        metric_name = st.selectbox("Chart metric", list(METRICS))
    part = hourly if window == "All hours" else hourly[hourly.hour < 4] if window == "Night" else hourly[hourly.hour >= 4]
    with st.container(border=True):
        heading("Hourly economics", metric_name)
        plot(hour_plot(part, METRICS[metric_name]))
    with st.expander("View hourly data"):
        table(part)

elif page == "Experiment Analysis":
    st.header(page)
    if experiment.empty:
        st.info("No experiment summary rows available.")
    else:
        for col, (_, row) in zip(st.columns(min(len(experiment), 4)), experiment.head(4).iterrows()):
            with col:
                metric(str(row["experiment_group"]).replace("_", " ").title() + " · CM / order",
                       money(row["cm_per_order"]), PASTELS[1] if row["cm_per_order"] >= 0 else PASTELS[4])
    groups = st.multiselect("Experiment groups", sorted(weekly.experiment_group.unique()),
                            default=sorted(weekly.experiment_group.unique()))
    part = weekly[weekly.experiment_group.isin(groups)]
    if part.empty:
        st.info("Select a group to view the trend.")
    else:
        with st.container(border=True):
            heading("Weekly night orders per user")
            plot(week_plot(part))
    st.subheader("Group summary")
    table(experiment)

elif page == "Data Quality":
    st.header(page)
    st.caption("Cleaning actions and checks from the supplied report.")
    table(quality)

elif page == "Business Questions":
    st.header(page)
    query = st.text_input("Search questions or answers")
    mask = answers.astype(str).apply(lambda col: col.str.contains(query, case=False, regex=False)).any(axis=1)
    part = answers[mask]
    st.caption(f"Showing {len(part)} of {len(answers)} answers")
    table(part)
    st.download_button("Download answers CSV", part.to_csv(index=False).encode("utf-8"),
                       "business_answers.csv", "text/csv")

