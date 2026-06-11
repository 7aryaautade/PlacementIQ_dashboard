import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="PlacementIQ",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Global CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
/* Base */
html, body, [data-testid="stAppViewContainer"] {
    background-color: #fff44f !important;
    font-family: 'Segoe UI', sans-serif;
}
[data-testid="stSidebar"] {
    background-color: #e8d800 !important;
    border-right: 2px solid #c9bb00;
}
[data-testid="stSidebar"] * { color: #111 !important; }

/* Main area */
[data-testid="stMain"] { background-color: #fff44f !important; }
section[data-testid="stMain"] > div { background-color: #fff44f !important; }

/* Titles */
h1 { font-weight: 700 !important; color: #111 !important; font-size: 28px !important; }
h2 { font-weight: 700 !important; color: #111 !important; font-size: 20px !important; }
h3 { font-weight: 700 !important; color: #111 !important; font-size: 16px !important; }

/* Subtitles / italic white text */
.subtitle {
    color: #fff !important;
    font-style: italic;
    font-size: 13px;
    margin-top: -6px;
    margin-bottom: 10px;
}

/* KPI card */
.kpi-card {
    background: rgba(255,255,255,0.28);
    border: 1.5px solid rgba(255,255,255,0.45);
    border-radius: 12px;
    padding: 16px 18px;
    text-align: center;
}
.kpi-label {
    font-size: 11px;
    font-weight: 700;
    color: #6b5e00;
    text-transform: uppercase;
    letter-spacing: 0.9px;
}
.kpi-value {
    font-size: 30px;
    font-weight: 700;
    color: #111;
    line-height: 1.1;
    margin: 4px 0;
}
.kpi-sub { font-size: 11px; color: #fff; font-style: italic; }
.badge-up {
    display: inline-block;
    background: #27500A;
    color: #C0DD97;
    font-size: 10px;
    font-weight: 700;
    padding: 2px 8px;
    border-radius: 20px;
    margin-top: 5px;
}
.badge-down {
    display: inline-block;
    background: #791F1F;
    color: #F7C1C1;
    font-size: 10px;
    font-weight: 700;
    padding: 2px 8px;
    border-radius: 20px;
    margin-top: 5px;
}

/* Chart container */
.chart-card {
    background: rgba(255,255,255,0.28);
    border: 1.5px solid rgba(255,255,255,0.4);
    border-radius: 12px;
    padding: 16px;
    margin-bottom: 14px;
}
.chart-title {
    font-size: 15px;
    font-weight: 700;
    color: #111;
    margin-bottom: 2px;
}

/* Table */
.styled-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 12px;
    color: #111;
}
.styled-table th {
    text-align: left;
    padding: 7px 8px;
    font-size: 10px;
    font-weight: 700;
    color: #6b5e00;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    border-bottom: 1.5px solid rgba(255,255,255,0.55);
}
.styled-table td {
    padding: 8px 8px;
    border-bottom: 1px solid rgba(255,255,255,0.3);
}
.pill-placed   { background:#27500A; color:#C0DD97; padding:2px 8px; border-radius:20px; font-size:10px; font-weight:700; }
.pill-progress { background:#633806; color:#FAC775; padding:2px 8px; border-radius:20px; font-size:10px; font-weight:700; }
.pill-notplaced{ background:#791F1F; color:#F7C1C1; padding:2px 8px; border-radius:20px; font-size:10px; font-weight:700; }

/* Sidebar nav labels */
.nav-section-label {
    font-size: 10px;
    font-weight: 700;
    color: #8a7a00 !important;
    text-transform: uppercase;
    letter-spacing: 1.2px;
    margin-top: 10px;
    margin-bottom: 2px;
}

/* Streamlit default element cleanup */
[data-testid="stMetric"] { background: transparent !important; }
.block-container { padding-top: 1.5rem !important; padding-bottom: 1rem !important; }
footer { visibility: hidden; }
#MainMenu { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='padding:4px 0 16px;border-bottom:1.5px solid #c9bb00;margin-bottom:12px;'>
        <div style='font-size:22px;font-weight:700;color:#111;letter-spacing:-0.5px;'>
            Placement<span style='color:#fff;'>IQ</span>
        </div>
        <div style='font-size:11px;color:#fff;font-style:italic;margin-top:2px;'>
            Smart placement analytics
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="nav-section-label">Overview</div>', unsafe_allow_html=True)
    page = st.radio(
        "",
        ["🏠  Dashboard", "👥  Students", "🏢  Companies"],
        label_visibility="collapsed",
    )

    st.markdown('<div class="nav-section-label">Insights</div>', unsafe_allow_html=True)
    page2 = st.radio(
        " ",
        ["📊  EDA Reports", "📈  Salary Trends", "🎓  Branch Analysis"],
        label_visibility="collapsed",
    )

    st.markdown('<div class="nav-section-label">Tools</div>', unsafe_allow_html=True)
    page3 = st.radio(
        "  ",
        ["🔍  Filters", "⬇️  Export Data", "⚙️  Settings"],
        label_visibility="collapsed",
    )

    st.markdown("""
    <div style='margin-top:24px;padding-top:14px;border-top:1.5px solid #c9bb00;
                display:flex;align-items:center;gap:10px;'>
        <div style='width:34px;height:34px;border-radius:50%;background:#111;
                    display:flex;align-items:center;justify-content:center;
                    font-size:12px;font-weight:700;color:#fff44f;flex-shrink:0;'>AD</div>
        <div>
            <div style='font-size:13px;font-weight:700;color:#111;'>Admin</div>
            <div style='font-size:11px;color:#fff;font-style:italic;'>Placement Officer</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ── Sample Data ───────────────────────────────────────────────────────────────
branches      = ["CSE", "ECE", "ME", "Civil", "IT"]
placed_count  = [45, 32, 28, 18, 26]
not_placed    = [12, 15, 18, 10,  9]
salary_ranges = ["2–4 LPA", "4–6 LPA", "6–8 LPA", "8–10 LPA", "10–12 LPA", "12+ LPA"]
salary_counts = [38, 52, 31, 16, 8, 4]
salary_colors = ["#1a6b3a","#278a4a","#2ca85c","#4aba74","#6ecc92","#9ddbb4"]

companies_df = pd.DataFrame({
    "Rank":    [1, 2, 3, 4, 5],
    "Company": ["TCS", "Infosys", "Wipro", "Cognizant", "Capgemini"],
    "Offers":  [24, 18, 14, 12, 10],
    "Avg CTC": ["3.6L", "4.0L", "3.8L", "4.2L", "4.5L"],
})

recent_df = pd.DataFrame({
    "Student":  ["Riya Sharma", "Arjun Mehta", "Priya Nair", "Sahil Khan", "Anjali Patel"],
    "Branch":   ["CSE", "ECE", "IT", "ME", "Civil"],
    "Status":   ["Placed", "Placed", "In Review", "Not Placed", "Placed"],
})

# ── Helper: Plotly theme ──────────────────────────────────────────────────────
PLOT_BG   = "rgba(255,255,255,0.18)"
PAPER_BG  = "rgba(0,0,0,0)"
FONT_CLR  = "#111"
GRID_CLR  = "rgba(0,0,0,0.07)"

def base_layout(**kwargs):
    return dict(
        plot_bgcolor=PLOT_BG,
        paper_bgcolor=PAPER_BG,
        font=dict(color=FONT_CLR, size=12),
        margin=dict(l=10, r=10, t=10, b=10),
        **kwargs,
    )

# ── Dashboard Page ────────────────────────────────────────────────────────────
if "Dashboard" in page:

    # Top bar
    col_t, col_yr = st.columns([3, 1])
    with col_t:
        st.markdown("<h1>Placement Overview</h1>", unsafe_allow_html=True)
        st.markdown('<p class="subtitle">Academic Year 2023–24 · All Branches</p>', unsafe_allow_html=True)
    with col_yr:
        yr = st.selectbox("", ["2023–24", "2022–23", "2021–22"], label_visibility="collapsed")

    # KPI cards
    k1, k2, k3, k4 = st.columns(4)
    kpis = [
        (k1, "Total Students", "215", "Eligible for placement", "up", "+12 vs last year"),
        (k2, "Placed",         "149", "Successfully placed",   "up", "69.3% rate"),
        (k3, "Avg Package",    "4.8L","Per annum (CTC)",        "up", "+0.6L vs last yr"),
        (k4, "Companies",      "38",  "Visited campus",        "down","-4 vs last year"),
    ]
    for col, label, val, sub, trend, badge in kpis:
        badge_cls = "badge-up" if trend == "up" else "badge-down"
        col.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{val}</div>
            <div class="kpi-sub">{sub}</div>
            <div class="{badge_cls}">{badge}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Charts row 1
    c1, c2 = st.columns(2)

    with c1:
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.markdown('<div class="chart-title">Placement by Branch</div>', unsafe_allow_html=True)
        st.markdown('<div class="subtitle">Placed vs not placed per department</div>', unsafe_allow_html=True)
        fig_bar = go.Figure()
        fig_bar.add_trace(go.Bar(
            name="Placed", x=branches, y=placed_count,
            marker_color="#1a6b3a", marker_line_width=0,
        ))
        fig_bar.add_trace(go.Bar(
            name="Not Placed", x=branches, y=not_placed,
            marker_color="#c9bb00", marker_line_width=0,
        ))
        fig_bar.update_layout(
            **base_layout(height=220, barmode="group",
                          legend=dict(orientation="h", y=1.12, x=0,
                                      font=dict(size=11)),
                          xaxis=dict(gridcolor=GRID_CLR),
                          yaxis=dict(gridcolor=GRID_CLR)),
        )
        st.plotly_chart(fig_bar, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    with c2:
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.markdown('<div class="chart-title">Placement Rate</div>', unsafe_allow_html=True)
        st.markdown('<div class="subtitle">Overall placed vs not placed</div>', unsafe_allow_html=True)
        fig_donut = go.Figure(go.Pie(
            labels=["Placed", "Not Placed"],
            values=[149, 66],
            hole=0.65,
            marker=dict(colors=["#1a6b3a", "#c9bb00"]),
            textinfo="percent",
            textfont=dict(size=13, color="#111"),
        ))
        fig_donut.update_layout(
            **base_layout(height=220,
                          legend=dict(orientation="h", y=-0.05, x=0.15,
                                      font=dict(size=11))),
            annotations=[dict(text="<b>69%</b><br>Placed", x=0.5, y=0.5,
                              font_size=14, showarrow=False, font_color="#111")]
        )
        st.plotly_chart(fig_donut, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    # Salary distribution
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    st.markdown('<div class="chart-title">Salary Package Distribution</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Number of students per package range (LPA)</div>', unsafe_allow_html=True)
    fig_sal = go.Figure(go.Bar(
        x=salary_ranges, y=salary_counts,
        marker_color=salary_colors,
        marker_line_width=0,
        text=salary_counts,
        textposition="outside",
        textfont=dict(color="#111", size=12),
    ))
    fig_sal.update_layout(
        **base_layout(height=200,
                      xaxis=dict(gridcolor=GRID_CLR),
                      yaxis=dict(gridcolor=GRID_CLR, showticklabels=False)),
    )
    st.plotly_chart(fig_sal, use_container_width=True, config={"displayModeBar": False})
    st.markdown('</div>', unsafe_allow_html=True)

    # Bottom tables
    b1, b2 = st.columns(2)

    with b1:
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.markdown('<div class="chart-title">Top Recruiting Companies</div>', unsafe_allow_html=True)
        st.markdown('<div class="subtitle">By number of offers made</div>', unsafe_allow_html=True)
        rows = ""
        for _, r in companies_df.iterrows():
            rows += f"<tr><td>{r['Rank']}</td><td>{r['Company']}</td><td>{r['Offers']}</td><td>{r['Avg CTC']}</td></tr>"
        st.markdown(f"""
        <table class="styled-table">
          <thead><tr><th>#</th><th>Company</th><th>Offers</th><th>Avg CTC</th></tr></thead>
          <tbody>{rows}</tbody>
        </table>""", unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with b2:
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.markdown('<div class="chart-title">Recent Placements</div>', unsafe_allow_html=True)
        st.markdown('<div class="subtitle">Latest student placement activity</div>', unsafe_allow_html=True)
        rows2 = ""
        for _, r in recent_df.iterrows():
            if r["Status"] == "Placed":
                pill = f'<span class="pill-placed">Placed</span>'
            elif r["Status"] == "In Review":
                pill = f'<span class="pill-progress">In Review</span>'
            else:
                pill = f'<span class="pill-notplaced">Not Placed</span>'
            rows2 += f"<tr><td>{r['Student']}</td><td>{r['Branch']}</td><td>{pill}</td></tr>"
        st.markdown(f"""
        <table class="styled-table">
          <thead><tr><th>Student</th><th>Branch</th><th>Status</th></tr></thead>
          <tbody>{rows2}</tbody>
        </table>""", unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

# ── Students Page ─────────────────────────────────────────────────────────────
elif "Students" in page:
    st.markdown("<h1>Students</h1>", unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Full student placement roster — filter and explore</p>', unsafe_allow_html=True)
    df_students = pd.DataFrame({
        "Name":    ["Riya Sharma","Arjun Mehta","Priya Nair","Sahil Khan","Anjali Patel",
                    "Dev Joshi","Meera Rao","Rohit Das","Sneha Pillai","Karan Gupta"],
        "Branch":  ["CSE","ECE","IT","ME","Civil","CSE","ECE","ME","IT","CSE"],
        "CGPA":    [8.9, 7.5, 8.2, 6.8, 7.1, 9.1, 7.8, 6.5, 8.4, 7.9],
        "Package": ["4.5L","3.8L","4.0L","—","3.6L","6.2L","4.2L","—","5.0L","4.8L"],
        "Status":  ["Placed","Placed","In Review","Not Placed","Placed",
                    "Placed","Placed","Not Placed","Placed","Placed"],
    })
    branch_filter = st.multiselect("Filter by Branch", branches, default=branches)
    filtered = df_students[df_students["Branch"].isin(branch_filter)]
    st.dataframe(filtered, use_container_width=True, hide_index=True)

# ── Companies Page ────────────────────────────────────────────────────────────
elif "Companies" in page:
    st.markdown("<h1>Companies</h1>", unsafe_allow_html=True)
    st.markdown('<p class="subtitle">All campus recruiters and offer details</p>', unsafe_allow_html=True)
    df_comp = pd.DataFrame({
        "Company":  ["TCS","Infosys","Wipro","Cognizant","Capgemini",
                     "HCL","Tech Mahindra","Accenture","IBM","Deloitte"],
        "Sector":   ["IT","IT","IT","IT","IT","IT","IT","Consulting","IT","Consulting"],
        "Offers":   [24,18,14,12,10,9,8,7,6,5],
        "Avg CTC":  ["3.6L","4.0L","3.8L","4.2L","4.5L","3.5L","3.9L","5.5L","5.0L","6.0L"],
        "Min CTC":  ["3.36L","3.6L","3.5L","3.8L","4.0L","3.2L","3.5L","5.0L","4.5L","5.5L"],
        "Max CTC":  ["4.0L","4.5L","4.2L","4.8L","5.0L","3.8L","4.3L","6.5L","6.0L","7.0L"],
    })
    st.dataframe(df_comp, use_container_width=True, hide_index=True)

# ── EDA Reports ───────────────────────────────────────────────────────────────
elif "EDA" in page2:
    st.markdown("<h1>EDA Reports</h1>", unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Exploratory data analysis — key distributions and patterns</p>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        fig = px.histogram(x=["8-8.5"]*12+["8.5-9"]*28+["9-9.5"]*18+["9.5-10"]*8+["7-7.5"]*20+["7.5-8"]*25,
                           title="CGPA Distribution",
                           color_discrete_sequence=["#1a6b3a"])
        fig.update_layout(**base_layout(height=260, title_font_color="#111"))
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    with c2:
        fig2 = px.bar(x=branches, y=[75, 68, 61, 64, 74],
                      title="Placement % by Branch",
                      color_discrete_sequence=["#1a6b3a"])
        fig2.update_layout(**base_layout(height=260, title_font_color="#111"))
        st.plotly_chart(fig2, use_container_width=True, config={"displayModeBar": False})

# ── Salary Trends ─────────────────────────────────────────────────────────────
elif "Salary" in page2:
    st.markdown("<h1>Salary Trends</h1>", unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Year-on-year salary growth across branches</p>', unsafe_allow_html=True)
    years = ["2020–21","2021–22","2022–23","2023–24"]
    fig = go.Figure()
    for br, vals in zip(["CSE","ECE","IT"],[
        [3.8,4.2,4.5,5.1],[3.2,3.5,3.8,4.3],[3.5,3.9,4.2,4.8]]):
        fig.add_trace(go.Scatter(x=years, y=vals, name=br, mode="lines+markers",
                                 line=dict(width=2)))
    fig.update_layout(**base_layout(height=320,
                                    yaxis=dict(title="Avg CTC (LPA)", gridcolor=GRID_CLR),
                                    legend=dict(orientation="h")))
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

# ── Branch Analysis ───────────────────────────────────────────────────────────
elif "Branch" in page2:
    st.markdown("<h1>Branch Analysis</h1>", unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Deep-dive into each department\'s placement performance</p>', unsafe_allow_html=True)
    fig = go.Figure(go.Bar(
        x=[p/(p+n)*100 for p,n in zip(placed_count,not_placed)],
        y=branches, orientation="h",
        marker_color="#1a6b3a", marker_line_width=0,
        text=[f"{p/(p+n)*100:.1f}%" for p,n in zip(placed_count,not_placed)],
        textposition="inside", textfont=dict(color="#fff"),
    ))
    fig.update_layout(**base_layout(height=280,
                                    xaxis=dict(title="Placement %", gridcolor=GRID_CLR),
                                    yaxis=dict(gridcolor="rgba(0,0,0,0)")))
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

# ── Filters ───────────────────────────────────────────────────────────────────
elif "Filters" in page3:
    st.markdown("<h1>Filters</h1>", unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Narrow down the data to what matters most</p>', unsafe_allow_html=True)
    st.multiselect("Branch", branches, default=branches)
    st.slider("Minimum CGPA", 5.0, 10.0, 6.0, step=0.1)
    st.slider("Package Range (LPA)", 0, 20, (2, 10))
    st.multiselect("Status", ["Placed", "Not Placed", "In Review"], default=["Placed","Not Placed","In Review"])
    st.button("Apply Filters")

# ── Export ────────────────────────────────────────────────────────────────────
elif "Export" in page3:
    st.markdown("<h1>Export Data</h1>", unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Download placement records in your preferred format</p>', unsafe_allow_html=True)
    df_exp = pd.DataFrame({
        "Name":   ["Riya Sharma","Arjun Mehta","Priya Nair","Sahil Khan","Anjali Patel"],
        "Branch": ["CSE","ECE","IT","ME","Civil"],
        "Status": ["Placed","Placed","In Review","Not Placed","Placed"],
        "Package":["4.5L","3.8L","—","—","3.6L"],
    })
    csv = df_exp.to_csv(index=False).encode("utf-8")
    st.download_button("⬇️ Download CSV", csv, "placement_data.csv", "text/csv")
    st.dataframe(df_exp, use_container_width=True, hide_index=True)

# ── Settings ──────────────────────────────────────────────────────────────────
elif "Settings" in page3:
    st.markdown("<h1>Settings</h1>", unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Configure your dashboard preferences</p>', unsafe_allow_html=True)
    st.text_input("Institute Name", value="ABC Engineering College")
    st.text_input("Academic Year", value="2023–24")
    st.selectbox("Default Branch View", ["All"] + branches)
    st.toggle("Show salary in chart labels", value=True)
    st.toggle("Enable export features", value=True)
    st.button("Save Settings")
