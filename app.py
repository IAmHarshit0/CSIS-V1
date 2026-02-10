import streamlit as st
import pandas as pd
import numpy as np

# ==========================================================
# PAGE CONFIG
# ==========================================================
st.set_page_config(
    page_title="CSIS — Customer Diagnostics",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================================
# DESIGN SYSTEM — BRIGHTER, CLEAN, REPORT-STYLE
# ==========================================================
st.markdown(
"""
<style>
.main {
    background-color: #0F172A; /* slate-900 */
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #0B1220;
}

/* Typography */
h1, h2, h3, h4 {
    color: #F8FAFC;
    font-weight: 600;
}
p, label {
    color: #CBD5E1;
}

/* Section containers */
/* ====== IMPROVED EXPANDED ISSUE CARD (MORE POP) ====== */
.section-box {
    background: linear-gradient(135deg, #111827, #0F172A);
    border-radius: 16px;
    padding: 22px 24px;
    margin: 20px 0;
    border: 1px solid #1F2937;
    box-shadow: 0px 8px 18px rgba(0, 0, 0, 0.35);
    position: relative;
}

/* Accent stripe on the left so it visually separates */
.section-box::before {
    content: "";
    position: absolute;
    left: 0;
    top: 10%;
    height: 80%;
    width: 5px;
    background: #38BDF8; /* your brand accent */
    border-radius: 0 8px 8px 0;
}

/* Make the issue title stand out more */
.section-box h3 {
    color: #38BDF8;
    margin-bottom: 8px;
}

/* Make metadata labels clearer */
.section-box b {
    color: #F8FAFC;
}

/* Slightly de-emphasize the metadata values */
.section-box span, .section-box br + b {
    color: #CBD5E1;
}

/* Metric cards (brighter accent) */
.metric-card {
    background: linear-gradient(135deg, #0F172A, #111827);
    border-radius: 14px;
    padding: 16px 18px;
    box-shadow: 0px 6px 14px rgba(0,0,0,0.35);
    border: 1px solid #1F2937;
}

/* Key observation cards (with flare) */
.obs-card {
    background: linear-gradient(135deg, #111827, #0F172A);
    border-left: 5px solid #38BDF8; /* sky-400 */
    border-radius: 12px;
    padding: 14px 16px;
    margin-bottom: 10px;
    box-shadow: 0px 4px 10px rgba(0,0,0,0.25);
}

/* Issue table */
.issue-table {
    background-color: #111827;
    border-radius: 12px;
    padding: 12px;
    border: 1px solid #1F2937;
}

/* Mini tag badges */
.tag-high {
    background-color: #7F1D1D;
    color: #FECACA;
    padding: 4px 8px;
    border-radius: 8px;
    font-size: 12px;
}
.tag-medium {
    background-color: #78350F;
    color: #FEF3C7;
    padding: 4px 8px;
    border-radius: 8px;
    font-size: 12px;
}
.tag-low {
    background-color: #064E3B;
    color: #D1FAE5;
    padding: 4px 8px;
    border-radius: 8px;
    font-size: 12px;
}

/* Quote boxes (used sparingly inside report) */
.quote-box {
    background-color: #0B1220;
    border-left: 4px solid #38BDF8;
    padding: 10px 12px;
    margin-bottom: 8px;
    border-radius: 6px;
    font-size: 13px;
    color: #E5E7EB;
}

/* Small divider */
.hr {
    height: 1px;
    background-color: #1F2937;
    margin: 16px 0;
}

.key-card {
    background: linear-gradient(135deg, #1f2937, #111827);
    color: white;
    padding: 18px;
    border-radius: 12px;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.2);
    margin-bottom: 10px;
}

.quote-box-large {
    background: linear-gradient(135deg, #1f2937, #111827);
    padding: 16px;
    border-left: 5px solid #38BDF8; /* matches your accent color */
    border-radius: 10px;
    margin-bottom: 10px;
    border: 1px solid #1F2937;
}

.quote-box-large p {
    color: #E5E7EB !important;  /* readable light text */
}

.metric-card span {
    color: #E5E7EB;
    font-weight: 500;
}

</style>
""",
unsafe_allow_html=True
)

# ==========================================================
# ISSUE LABELS (YOUR TAXONOMY)
# ==========================================================
CLUSTER_LABELS = {
    0:  "Mixed strong reactions (low confidence)",
    1:  "Reminders & notifications failing",
    2:  "Calendar usability & ads friction",
    3:  "Premium / paywall complaints",
    40: "Access, login & connectivity issues",
    41: "Scheduling & routine logic bugs",
    42: "Crashes, bugs & performance failures",
    5:  "Widget issues after updates",
    6:  "Sync failures",
    7:  "Account & sign-in issues",
    8:  "Basic features locked behind premium",
    9:  "Recurring tasks & task bugs"
}

# ==========================================================
# LOAD DATA
# ==========================================================
@st.cache_data
def load_data():
    reviews = pd.read_csv("data/reviews_with_clusters.csv")
    issues = pd.read_csv("data/top3_issues_v2.csv")

    if "issue_label" not in issues.columns:
        issues["issue_label"] = issues["cluster_v2"].map(CLUSTER_LABELS)

    return reviews, issues

reviews_df, issues_df = load_data()

# ==========================================================
# SIDEBAR — SIMPLE NAV
# ==========================================================
with st.sidebar:
    st.title("🧠 CSIS")
    st.markdown("**Customer Signal Intelligence System**")

    selected_app = st.selectbox(
        "Select Application",
        sorted(reviews_df["appId"].unique())
    )

# Filter for selected app
app_issues = issues_df[issues_df["appId"] == selected_app].copy()
app_reviews = reviews_df[reviews_df["appId"] == selected_app]

# ==========================================================
# HEADER
# ==========================================================
st.title(f"📊 Diagnostic Report — {selected_app}")
st.markdown(
"""
**Purpose:** Surface prioritized customer issues with evidence, confidence, and action signals —  
designed for product managers, CX, and leadership (not ML engineers).
"""
)
st.markdown('<div class="hr"></div>', unsafe_allow_html=True)

# ==========================================================
# RISK TAG FUNCTION
# ==========================================================
def risk_tag(score):
    if score >= 0.7:
        return '<span class="tag-high">High Risk</span>'
    elif score >= 0.4:
        return '<span class="tag-medium">Medium Risk</span>'
    else:
        return '<span class="tag-low">Low Risk</span>'

# ==========================================================
# ================= REVISED EXECUTIVE SUMMARY (FIXED + BRIGHTER)
# ==========================================================

st.markdown("## 📌 Executive Summary")

# --- Metric row (fixed: no broken HTML wrappers) ---
m1, m2, m3, m4 = st.columns(4)

with m1:
    with st.container():
        st.markdown('<div class="metric-card"><h4>Total Negative Reviews</h4></div>', unsafe_allow_html=True)
        st.metric("", len(app_reviews))

with m2:
    top_issue = app_issues.sort_values("priority_score", ascending=False).iloc[0]
    with st.container():
        st.markdown('<div class="metric-card"><h4>Most Dominant Theme</h4></div>', unsafe_allow_html=True)
        st.metric("", top_issue["issue_label"])

with m3:
    with st.container():
        st.markdown('<div class="metric-card"><h4>Max Priority Score</h4></div>', unsafe_allow_html=True)
        st.metric("", round(app_issues["priority_score"].max(), 3))

with m4:
    avg_reply = app_issues["dev_reply_rate"].mean() * 100
    with st.container():
        st.markdown('<div class="metric-card"><h4>Avg Dev Reply Rate</h4></div>', unsafe_allow_html=True)
        st.metric("", f"{avg_reply:.1f}%")

st.markdown('<div class="hr"></div>', unsafe_allow_html=True)

# ==========================================================
# ================= KEY OBSERVATIONS (PARALLEL + FLASHY)
# ==========================================================

st.markdown("## 🔍 Key Observations")

top3 = app_issues.sort_values("priority_score", ascending=False).head(3)

c1, c2, c3 = st.columns(3)

cards = [c1, c2, c3]

for i, (_, row) in enumerate(top3.iterrows()):
    with cards[i]:
        st.markdown(
            f"""
            <div class="key-card">
            <h4>{row['issue_label']}</h4>
            <p><b>Share of complaints:</b> {row['review_share']*100:.1f}%</p>
            <p><b>Avg thumbs-up:</b> {row['avg_thumbs']:.2f}</p>
            <p><b>Dev reply rate:</b> {row['dev_reply_rate']*100:.1f}%</p>
            <p><b>Trend:</b> {row['trend']}</p>
            <p><b>Risk:</b> {risk_tag(row['priority_score'])}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

st.markdown('<div class="hr"></div>', unsafe_allow_html=True)

# -------- REDESIGNED ACTION TABLE (CENTERED + CLEANER) --------
st.markdown("## 🔥 Ranked Issues (Action View)")

issue_table = app_issues.sort_values("priority_score", ascending=False)[
    ["issue_label", "review_share", "avg_thumbs", "dev_reply_rate", "trend", "priority_score"]
].copy()

issue_table["review_share"] = (issue_table["review_share"] * 100).round(1).astype(str) + "%"
issue_table["dev_reply_rate"] = (issue_table["dev_reply_rate"] * 100).round(1).astype(str) + "%"
issue_table["priority_score"] = issue_table["priority_score"].round(3)
issue_table["Risk"] = issue_table["priority_score"].apply(risk_tag)

# Center everything in table
styled_html = issue_table.to_html(
    escape=False,
    index=False,
    justify="center"
)

st.markdown(
    f"""
    <div class="issue-table" style="text-align:center;">
    {styled_html}
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown('<div class="hr"></div>', unsafe_allow_html=True)

# ==========================================================
# ================= REVISED DIAGNOSTICS (EXPANDED + VARIED ACTIONS)
# ==========================================================

st.markdown("## 🧾 Issue Diagnostics (Deep Dive)")

# Custom action map (NON-REPETITIVE)
ACTION_MAP = {
    "Crashes, bugs & performance failures":
        "• Reproduce top 5 crashes\n• Review recent releases\n• Add error logging\n• Reduce ANRs / startup time\n• Publish status update",
    "Premium / paywall complaints":
        "• Revisit pricing tiers\n• Improve feature clarity\n• Consider freemium trial\n• Reduce aggressive upsells",
    "Calendar usability & ads friction":
        "• Reduce full-screen ads\n• Improve time-picker UX\n• Add clearer sync status",
    "Sync failures":
        "• Add background sync reliability\n• Improve conflict resolution\n• Better error messages",
    "Account & sign-in issues":
        "• Simplify login flow\n• Improve Microsoft/Google auth\n• Add offline fallback",
    "Recurring tasks & task bugs":
        "• Fix repeat logic\n• Improve reminder reliability\n• Better state persistence",
}

for _, row in app_issues.sort_values("priority_score", ascending=False).iterrows():

    cluster_id = row["cluster_v2"]
    issue_name = row["issue_label"]

    evidence = (
        app_reviews[app_reviews["cluster_v2"] == cluster_id]["content"]
        .sample(min(5, 25), random_state=42)
        .tolist()
    )

    # -------- EXPANDED ISSUE CARD (LESS CRAMPED) --------
    st.markdown(
        f"""
        <div class="section-box">
            <h3>📌 {issue_name}</h3>
            <div style="line-height:1.6;">
                <b>Share of complaints:</b> {row['review_share']*100:.1f}%<br>
                <b>Avg thumbs-up:</b> {row['avg_thumbs']:.2f}<br>
                <b>Dev reply rate:</b> {row['dev_reply_rate']*100:.1f}%<br>
                <b>Trend:</b> {row['trend']}<br>
                <b>Risk:</b> {risk_tag(row['priority_score'])}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    # -------- VARIED RECOMMENDED ACTIONS --------
    st.markdown("### Recommended Action")

    actions = ACTION_MAP.get(issue_name, 
        "• Review evidence\n• Prioritize by effort vs impact\n• Monitor trend"
    )

    # Format actions properly as separate lines
    formatted_actions = actions.replace("•", "\n•")

    if row["priority_score"] >= 0.7:
        st.error(formatted_actions)
    elif row["priority_score"] >= 0.4:
        st.info(formatted_actions)
    else:
        st.success("• Monitor; no immediate action required")

    # -------- CUSTOMER EVIDENCE (5 QUOTES) --------
    st.markdown("### 🧾 Customer Evidence (Representative Samples)")

    for ex in evidence[:5]:
        st.markdown(
            f"""
            <div class="quote-box-large">
            <p style="font-size:16px;">“{ex}”</p>
            </div>
            """,
            unsafe_allow_html=True
        )

# ==========================================================
# ================= CUSTOM NUMERIC CONCLUSION (NO GENAI FLUFF)
# ==========================================================

st.markdown("## ✅ Conclusion (Data-based)")

total_issues = len(app_issues)
high_risk = (app_issues["priority_score"] >= 0.7).sum()
medium_risk = ((app_issues["priority_score"] >= 0.4) & (app_issues["priority_score"] < 0.7)).sum()
low_risk = (app_issues["priority_score"] < 0.4).sum()

st.markdown(
f"""
<div class="section-box">
<b>Summary for {selected_app}:</b><br><br>
• Total distinct issues identified: {total_issues}<br>
• High-risk issues: {high_risk}<br>
• Medium-risk issues: {medium_risk}<br>
• Low-risk issues: {low_risk}<br>
• Most dominant theme: <b>{top_issue['issue_label']}</b> ({top_issue['review_share']*100:.1f}% of complaints)<br>
• Overall dev reply rate: {avg_reply:.1f}%<br><br>

<b>Interpretation:</b><br>
The data suggests that product reliability and core functionality dominate negative sentiment.  
Addressing the top high-risk themes would likely yield the largest reduction in negative reviews.
</div>
""",
unsafe_allow_html=True
)

st.markdown('<div class="hr"></div>', unsafe_allow_html=True)


