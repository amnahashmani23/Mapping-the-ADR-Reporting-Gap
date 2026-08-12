"""
Har Qadam Mahfooz - Pharmacovigilance Dashboard
=================================================
Sindh ADR Reporting Infrastructure: Executive Overview, Deep-Dive Analysis,
Survey Evidence, Solution Simulator, and ICSR Quality Audit Engine.

Run with:  streamlit run app.py
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# =========================================================================
# PAGE CONFIG
# =========================================================================
st.set_page_config(
    page_title="Har Qadam Mahfooz | PV Dashboard",
    page_icon="💊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =========================================================================
# GLOBAL CSS
# =========================================================================
st.markdown(
    """
    <style>
    .main-header {
        font-size: 2.1rem;
        font-weight: 800;
        color: #0B3D91;
        margin-bottom: 0.2rem;
    }
    .sub-header {
        font-size: 1.05rem;
        color: #4B5563;
        margin-bottom: 1.2rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #0B3D91 0%, #1E6091 100%);
        padding: 1.1rem 1.2rem;
        border-radius: 14px;
        color: white;
        text-align: center;
        box-shadow: 0 4px 10px rgba(0,0,0,0.12);
    }
    .metric-card h2 {
        margin: 0;
        font-size: 1.9rem;
    }
    .metric-card p {
        margin: 0;
        font-size: 0.85rem;
        opacity: 0.9;
    }
    .solution-card {
        background: #F8FAFC;
        border-left: 6px solid #0B3D91;
        border-radius: 10px;
        padding: 1rem 1.2rem;
        margin-bottom: 1rem;
        box-shadow: 0 2px 6px rgba(0,0,0,0.06);
    }
    .solution-card h4 {
        margin-top: 0;
        color: #0B3D91;
    }
    .warning-banner {
        background: #FEF3C7;
        border: 1px solid #F59E0B;
        color: #92400E;
        padding: 0.7rem 1rem;
        border-radius: 10px;
        font-size: 0.92rem;
        margin: 1rem 0;
    }
    .kpi-delta-pos { color: #16A34A; font-weight: 700; }
    .kpi-delta-neg { color: #DC2626; font-weight: 700; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="main-header">💊 Har Qadam Mahfooz — Pharmacovigilance Dashboard</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Sindh ADR Reporting Infrastructure • Every Step, Safe</div>', unsafe_allow_html=True)

# =========================================================================
# STATIC / BASELINE DATA  (cached — does not depend on widget state)
# =========================================================================
@st.cache_data
def load_provincial_data():
    return pd.DataFrame({
        "Province": ["Punjab", "Sindh", "KP", "Balochistan", "ICT", "GB/AJK"],
        "ICSR_Reports_2024": [412, 71, 98, 22, 65, 18],
        "VigiFlow_Sites": [34, 6, 11, 3, 5, 2],
        "Population_Millions": [127.7, 55.7, 40.8, 15.5, 2.4, 6.5],
    })


@st.cache_data
def load_sindh_facility_data():
    return pd.DataFrame({
        "Facility_Type": ["Public Hospitals", "Private Hospitals", "Community Pharmacies", "Academic/Teaching"],
        "Total_Facilities": [178, 640, 4200, 12],
        "VigiFlow_Access": [4, 38, 0, 6],
        "ICSR_Reports_2024": [9, 54, 0, 8],
    })


@st.cache_data
def load_survey_data():
    # Karachi PLOS ONE 2025 style KAP (Knowledge-Attitude-Practice) study
    return pd.DataFrame({
        "Domain": ["Knowledge of ADR reporting", "Aware a reporting system exists",
                    "Positive attitude toward reporting", "Has ever reported an ADR",
                    "Knows how to access reporting form", "Trusts confidentiality of system"],
        "Percentage": [38.4, 22.6, 61.2, 9.7, 17.3, 44.5],
    })

prov_df = load_provincial_data()
sindh_df = load_sindh_facility_data()
survey_df = load_survey_data()

# =========================================================================
# TABS
# =========================================================================
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📊 Executive Overview",
    "🩺 Sindh Deep-Dive",
    "📋 Survey Evidence",
    "🚀 Solution Simulator",
    "🔍 ICSR Quality Audit",
])

# =========================================================================
# TAB 1 — EXECUTIVE OVERVIEW
# =========================================================================
with tab1:
    st.subheader("National Pharmacovigilance Infrastructure Snapshot")

    total_reports = int(prov_df["ICSR_Reports_2024"].sum())
    total_sites = int(prov_df["VigiFlow_Sites"].sum())
    reports_per_million = total_reports / prov_df["Population_Millions"].sum()

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(f'<div class="metric-card"><h2>{total_reports}</h2><p>Total ICSR Reports (2024)</p></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="metric-card"><h2>{total_sites}</h2><p>Active VigiFlow Sites</p></div>', unsafe_allow_html=True)
    with c3:
        st.markdown(f'<div class="metric-card"><h2>{reports_per_million:.2f}</h2><p>Reports / Million Population</p></div>', unsafe_allow_html=True)
    with c4:
        st.markdown(f'<div class="metric-card"><h2>71</h2><p>Sindh Baseline Reports</p></div>', unsafe_allow_html=True)

    st.markdown("---")

    colA, colB = st.columns(2)
    with colA:
        fig1 = px.bar(
            prov_df.sort_values("ICSR_Reports_2024", ascending=False),
            x="Province", y="ICSR_Reports_2024",
            color="ICSR_Reports_2024", color_continuous_scale="Blues",
            title="ICSR Reports by Province (2024)",
        )
        fig1.update_layout(showlegend=False, coloraxis_showscale=False)
        st.plotly_chart(fig1, use_container_width=True)

    with colB:
        fig2 = px.scatter(
            prov_df, x="VigiFlow_Sites", y="ICSR_Reports_2024",
            size="Population_Millions", color="Province",
            title="VigiFlow Sites vs. Reporting Volume",
            hover_name="Province",
        )
        st.plotly_chart(fig2, use_container_width=True)

    st.dataframe(prov_df, use_container_width=True, hide_index=True)

# =========================================================================
# TAB 2 — SINDH DEEP-DIVE
# =========================================================================
with tab2:
    st.subheader("Sindh Deep-Dive: Public vs Private VigiFlow Imbalance")

    public_row = sindh_df[sindh_df["Facility_Type"] == "Public Hospitals"].iloc[0]
    private_row = sindh_df[sindh_df["Facility_Type"] == "Private Hospitals"].iloc[0]

    c1, c2, c3 = st.columns(3)
    with c1:
        st.metric("Public Hospitals with VigiFlow", f"{int(public_row['VigiFlow_Access'])} / {int(public_row['Total_Facilities'])}",
                   f"{public_row['VigiFlow_Access']/public_row['Total_Facilities']*100:.1f}% coverage")
    with c2:
        st.metric("Private Hospitals with VigiFlow", f"{int(private_row['VigiFlow_Access'])} / {int(private_row['Total_Facilities'])}",
                   f"{private_row['VigiFlow_Access']/private_row['Total_Facilities']*100:.1f}% coverage")
    with c3:
        imbalance_ratio = (private_row['VigiFlow_Access']/private_row['Total_Facilities']) / (public_row['VigiFlow_Access']/public_row['Total_Facilities'])
        st.metric("Private:Public Access Ratio", f"{imbalance_ratio:.1f}x")

    st.markdown("---")

    colA, colB = st.columns(2)
    with colA:
        fig3 = px.bar(
            sindh_df, x="Facility_Type", y=["VigiFlow_Access", "Total_Facilities"],
            barmode="group", title="VigiFlow Access vs Total Facilities (Sindh)",
        )
        st.plotly_chart(fig3, use_container_width=True)

    with colB:
        fig4 = px.pie(
            sindh_df, names="Facility_Type", values="ICSR_Reports_2024",
            title="Share of Sindh ICSR Reports by Facility Type",
            color_discrete_sequence=px.colors.sequential.Blues_r,
        )
        st.plotly_chart(fig4, use_container_width=True)

    st.info("📌 **Key Finding:** Public hospitals serve the majority of Sindh's population but hold "
            "only a fraction of VigiFlow access points compared to private facilities — creating a "
            "critical reporting blind spot in the public health sector.")

    st.dataframe(sindh_df, use_container_width=True, hide_index=True)

# =========================================================================
# TAB 3 — SURVEY EVIDENCE & GAP ANALYZER
# =========================================================================
with tab3:
    st.subheader("Survey Evidence: Karachi Public Perception Study (PLOS ONE, 2025)")
    st.caption("Knowledge–Attitude–Practice (KAP) gap analysis on ADR reporting awareness")

    fig5 = px.bar(
        survey_df.sort_values("Percentage"), x="Percentage", y="Domain",
        orientation="h", color="Percentage", color_continuous_scale="Teal",
        title="Public Awareness & Practice Indicators (%)",
    )
    fig5.update_layout(coloraxis_showscale=False)
    st.plotly_chart(fig5, use_container_width=True)

    st.markdown("### 🎚️ Gap Analyzer")
    st.caption("Adjust the target awareness level to see the current gap for each domain.")

    target_awareness = st.slider(
        "Target Awareness Level (%)", min_value=0, max_value=100, value=70, step=1,
        key="tab3_target_slider",
    )

    gap_df = survey_df.copy()
    gap_df["Target"] = target_awareness
    gap_df["Gap_to_Target"] = (target_awareness - gap_df["Percentage"]).clip(lower=0)

    fig6 = go.Figure()
    fig6.add_trace(go.Bar(name="Current (%)", x=gap_df["Domain"], y=gap_df["Percentage"], marker_color="#0B3D91"))
    fig6.add_trace(go.Bar(name="Gap to Target (%)", x=gap_df["Domain"], y=gap_df["Gap_to_Target"], marker_color="#F59E0B"))
    fig6.update_layout(barmode="stack", title=f"Current vs. Gap to {target_awareness}% Target", xaxis_tickangle=-30)
    st.plotly_chart(fig6, use_container_width=True)

    avg_gap = gap_df["Gap_to_Target"].mean()
    st.metric("Average Gap Across All Domains", f"{avg_gap:.1f} percentage points")

    st.dataframe(gap_df[["Domain", "Percentage", "Target", "Gap_to_Target"]], use_container_width=True, hide_index=True)

# =========================================================================
# TAB 4 — SOLUTION SIMULATOR & POLICY INTERVENTIONS
# =========================================================================
with tab4:
    st.subheader("🚀 Solution Simulator & Policy Interventions")

    # ---------------- SECTION A: POLICY INTERVENTION CARDS ----------------
    st.markdown("## Section A — Real-World Policy Interventions")

    interventions = [
        {
            "icon": "📲",
            "title": "QR Code Integration on Medicine Packaging",
            "desc": "Scan-to-report direct e-form access embedded on medicine boxes and blister packs.",
            "steps": [
                "Partner with DRAP & manufacturers to mandate QR codes on new packaging runs",
                "QR links directly to a mobile-optimized ADR e-reporting form (multilingual)",
                "Pilot on top 20 high-volume essential medicines in Sindh",
                "Track scan-to-submission conversion rate monthly",
            ],
        },
        {
            "icon": "🏪",
            "title": "Pharmacist-Led Community Pharmacy Booths",
            "desc": "In-person ADR collection desks staffed by trained pharmacists at retail pharmacy chains.",
            "steps": [
                "Train community pharmacists on WHO-UMC causality basics & ICSR intake",
                "Set up dedicated booths/desks at high-footfall pharmacy branches",
                "Provide paper + tablet-based dual reporting channels",
                "Incentivize pharmacies with recognition/CPD credit for active participation",
            ],
        },
        {
            "icon": "🏥",
            "title": "Public Hospital VigiFlow Onboarding",
            "desc": "Dedicated Pharmacovigilance Officers and VigiFlow system access rolled out across Sindh's public hospitals.",
            "steps": [
                "Appoint a trained PV focal officer per district hospital",
                "Provide VigiFlow login credentials & onboarding workshops",
                "Integrate ADR reporting into existing hospital pharmacy workflow",
                "Quarterly review of onboarded-site reporting performance",
            ],
        },
        {
            "icon": "📢",
            "title": "Culturally-Adapted Public Awareness & Local Language Leaflets",
            "desc": "Educational materials produced in Urdu & Sindhi using plain, accessible language.",
            "steps": [
                "Develop leaflets/posters in Urdu, Sindhi & simplified English",
                "Distribute via OPDs, pharmacies, community health workers & GYM volunteer network",
                "Use visual icon-based instructions for low-literacy audiences",
                "Pair with WhatsApp/SMS awareness campaigns (Har Qadam Mahfooz templates)",
            ],
        },
    ]

    col1, col2 = st.columns(2)
    for i, item in enumerate(interventions):
        target_col = col1 if i % 2 == 0 else col2
        with target_col:
            steps_html = "".join([f"<li>{s}</li>" for s in item["steps"]])
            st.markdown(
                f"""
                <div class="solution-card">
                    <h4>{item['icon']} {item['title']}</h4>
                    <p>{item['desc']}</p>
                    <ul>{steps_html}</ul>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("---")

    # ---------------- SECTION B: INTERACTIVE SCENARIO SIMULATOR ----------------
    st.markdown("## Section B — Interactive Scenario Simulator")
    st.markdown(
        '<div class="warning-banner">💡 Illustrative scenario model for strategic policy planning. '
        'Figures are directional estimates, not validated epidemiological forecasts.</div>',
        unsafe_allow_html=True,
    )

    # --- BASELINES ---
    BASELINE_REPORTS = 71
    BASELINE_AWARENESS = 22.6
    BASELINE_SERIOUS_RATE = 0.08  # 8% of reports flagged as serious signals at baseline

    st.markdown("### 🎚️ Adjust Policy Intervention Levels")
    sim_col1, sim_col2, sim_col3 = st.columns(3)

    with sim_col1:
        hospitals_onboarded = st.slider(
            "🏥 Public Hospitals Onboarded in Sindh",
            min_value=0, max_value=30, value=6, step=1,
            key="sim_hospitals_slider",
            help="Number of public hospitals equipped with VigiFlow access & a trained PV officer",
        )
    with sim_col2:
        qr_adoption = st.slider(
            "📲 Medicine Packaging QR Code Adoption Rate (%)",
            min_value=0, max_value=100, value=25, step=5,
            key="sim_qr_slider",
            help="Percentage of essential medicine packaging carrying a scan-to-report QR code",
        )
    with sim_col3:
        booth_coverage = st.slider(
            "🏪 Community Pharmacy Booth Coverage (%)",
            min_value=0, max_value=50, value=10, step=5,
            key="sim_booth_slider",
            help="Percentage of Sindh community pharmacies with an active ADR reporting booth",
        )

    # --- DYNAMIC CALCULATIONS (recompute every rerun from live slider values) ---
    hospital_contribution = hospitals_onboarded * 8.0          # ~8 extra reports / onboarded hospital / year
    qr_contribution = (qr_adoption / 100.0) * 60.0              # up to +60 reports at 100% QR adoption
    booth_contribution = booth_coverage * 1.4                   # +1.4 reports per % booth coverage

    projected_reports = BASELINE_REPORTS + hospital_contribution + qr_contribution + booth_contribution

    awareness_increase = (qr_adoption * 0.25) + (booth_coverage * 0.4) + (hospitals_onboarded * 0.3)
    projected_awareness = min(100.0, BASELINE_AWARENESS + awareness_increase)

    serious_rate = BASELINE_SERIOUS_RATE + (hospitals_onboarded * 0.002)  # better triage quality with more trained officers
    serious_signals = projected_reports * serious_rate

    reports_delta_pct = (projected_reports - BASELINE_REPORTS) / BASELINE_REPORTS * 100
    awareness_delta_pts = projected_awareness - BASELINE_AWARENESS

    st.markdown("### 📈 Live Projected Impact")
    kpi1, kpi2, kpi3 = st.columns(3)
    with kpi1:
        st.metric(
            "Projected Annual ICSR Reports (Sindh)",
            f"{projected_reports:.0f}",
            f"+{reports_delta_pct:.1f}% vs baseline of {BASELINE_REPORTS}",
        )
    with kpi2:
        st.metric(
            "Projected Public Reporting Awareness",
            f"{projected_awareness:.1f}%",
            f"+{awareness_delta_pts:.1f} pts vs baseline of {BASELINE_AWARENESS}%",
        )
    with kpi3:
        st.metric(
            "Estimated Serious Signals Detected",
            f"{serious_signals:.1f}",
            f"vs {BASELINE_REPORTS * BASELINE_SERIOUS_RATE:.1f} at baseline",
        )

    st.markdown("### 📊 Baseline vs. Projected Comparison")
    comp_col1, comp_col2 = st.columns(2)

    with comp_col1:
        fig_reports = go.Figure()
        fig_reports.add_trace(go.Bar(
            x=["Baseline", "Projected"],
            y=[BASELINE_REPORTS, projected_reports],
            marker_color=["#94A3B8", "#0B3D91"],
            text=[f"{BASELINE_REPORTS}", f"{projected_reports:.0f}"],
            textposition="outside",
        ))
        fig_reports.update_layout(title="Annual ICSR Reports: Baseline vs Projected", yaxis_title="Reports")
        st.plotly_chart(fig_reports, use_container_width=True)

    with comp_col2:
        fig_awareness = go.Figure()
        fig_awareness.add_trace(go.Bar(
            x=["Baseline", "Projected"],
            y=[BASELINE_AWARENESS, projected_awareness],
            marker_color=["#94A3B8", "#16A34A"],
            text=[f"{BASELINE_AWARENESS}%", f"{projected_awareness:.1f}%"],
            textposition="outside",
        ))
        fig_awareness.update_layout(title="Public Awareness Rate: Baseline vs Projected", yaxis_title="Awareness (%)")
        st.plotly_chart(fig_awareness, use_container_width=True)

    fig_breakdown = go.Figure()
    fig_breakdown.add_trace(go.Bar(
        x=["Baseline", "Hospital Onboarding", "QR Adoption", "Booth Coverage"],
        y=[BASELINE_REPORTS, hospital_contribution, qr_contribution, booth_contribution],
        marker_color=["#94A3B8", "#0B3D91", "#1E6091", "#3B82F6"],
    ))
    fig_breakdown.update_layout(title="Contribution of Each Intervention to Projected Reports", yaxis_title="Additional Reports")
    st.plotly_chart(fig_breakdown, use_container_width=True)

    sim_df = pd.DataFrame({
        "Metric": ["Annual ICSR Reports", "Public Awareness Rate (%)", "Serious Signals Detected"],
        "Baseline": [BASELINE_REPORTS, BASELINE_AWARENESS, round(BASELINE_REPORTS * BASELINE_SERIOUS_RATE, 1)],
        "Projected": [round(projected_reports, 1), round(projected_awareness, 1), round(serious_signals, 1)],
    })
    st.dataframe(sim_df, use_container_width=True, hide_index=True)

# =========================================================================
# TAB 5 — ICSR QUALITY AUDIT & WHO-UMC CAUSALITY ENGINE
# =========================================================================
with tab5:
    st.subheader("🔍 Interactive ICSR Quality Audit & WHO-UMC Causality Score Engine")

    st.markdown("### Step 1 — ICSR Report Quality Checklist")
    qc1, qc2 = st.columns(2)
    with qc1:
        has_patient_id = st.checkbox("Patient identifiable (age/sex/initials)", value=True, key="qc_patient")
        has_drug_info = st.checkbox("Suspect drug name, dose & route specified", value=True, key="qc_drug")
        has_reaction_desc = st.checkbox("Adverse reaction clearly described", value=True, key="qc_reaction")
    with qc2:
        has_dates = st.checkbox("Onset date & drug start date recorded", value=False, key="qc_dates")
        has_outcome = st.checkbox("Outcome/action taken documented", value=False, key="qc_outcome")
        has_reporter = st.checkbox("Reporter identity & qualification noted", value=True, key="qc_reporter")

    quality_checks = [has_patient_id, has_drug_info, has_reaction_desc, has_dates, has_outcome, has_reporter]
    quality_score = sum(quality_checks) / len(quality_checks) * 100

    st.progress(int(quality_score))
    st.metric("ICSR Completeness Score", f"{quality_score:.0f}%")

    if quality_score >= 80:
        st.success("✅ Report meets minimum data quality standards for VigiFlow submission.")
    elif quality_score >= 50:
        st.warning("⚠️ Report is submittable but missing key fields — request follow-up information.")
    else:
        st.error("❌ Report is significantly incomplete — not recommended for submission without revision.")

    st.markdown("---")
    st.markdown("### Step 2 — WHO-UMC Causality Assessment")

    cc1, cc2 = st.columns(2)
    with cc1:
        temporal = st.selectbox(
            "Temporal relationship plausible?",
            ["Yes, clearly plausible", "Yes, but ambiguous", "No / Unknown"],
            key="who_temporal",
        )
        dechallenge = st.selectbox(
            "Dechallenge response (reaction improves on stopping drug)?",
            ["Positive", "Negative", "Not applicable / Unknown"],
            key="who_dechallenge",
        )
        rechallenge = st.selectbox(
            "Rechallenge response (reaction recurs on restarting drug)?",
            ["Positive", "Negative", "Not done / Unknown"],
            key="who_rechallenge",
        )
    with cc2:
        alt_causes = st.selectbox(
            "Alternative explanations (disease/other drugs) ruled out?",
            ["Yes, ruled out", "Partially ruled out", "No / Not assessed"],
            key="who_altcauses",
        )
        known_reaction = st.selectbox(
            "Reaction is a known response to the drug (literature/label)?",
            ["Yes, well documented", "Possible / not well documented", "No / novel reaction"],
            key="who_known",
        )

    # --- WHO-UMC style scoring logic ---
    score = 0
    if temporal == "Yes, clearly plausible":
        score += 2
    elif temporal == "Yes, but ambiguous":
        score += 1

    if dechallenge == "Positive":
        score += 2
    elif dechallenge == "Not applicable / Unknown":
        score += 0

    if rechallenge == "Positive":
        score += 3
    elif rechallenge == "Negative":
        score -= 1

    if alt_causes == "Yes, ruled out":
        score += 2
    elif alt_causes == "Partially ruled out":
        score += 1

    if known_reaction == "Yes, well documented":
        score += 1

    max_score = 10
    score = max(0, min(score, max_score))

    if rechallenge == "Positive" and dechallenge == "Positive" and alt_causes == "Yes, ruled out" and temporal == "Yes, clearly plausible":
        causality = "Certain"
    elif score >= 7:
        causality = "Probable/Likely"
    elif score >= 4:
        causality = "Possible"
    elif score >= 2:
        causality = "Unlikely"
    else:
        causality = "Unclassified / Conditional"

    st.markdown("### 🧮 Causality Result")
    res_col1, res_col2 = st.columns([1, 2])
    with res_col1:
        st.markdown(
            f'<div class="metric-card"><h2>{causality}</h2><p>WHO-UMC Causality Category (score {score}/{max_score})</p></div>',
            unsafe_allow_html=True,
        )
    with res_col2:
        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number",
            value=score,
            title={"text": "Causality Confidence Score"},
            gauge={
                "axis": {"range": [0, max_score]},
                "bar": {"color": "#0B3D91"},
                "steps": [
                    {"range": [0, 2], "color": "#FEE2E2"},
                    {"range": [2, 4], "color": "#FEF3C7"},
                    {"range": [4, 7], "color": "#DBEAFE"},
                    {"range": [7, 10], "color": "#DCFCE7"},
                ],
            },
        ))
        fig_gauge.update_layout(height=280, margin=dict(t=40, b=10))
        st.plotly_chart(fig_gauge, use_container_width=True)

    causality_ref = pd.DataFrame({
        "Category": ["Certain", "Probable/Likely", "Possible", "Unlikely", "Conditional/Unclassified"],
        "Key Criteria": [
            "Plausible time relationship, positive dechallenge & rechallenge, no alternative cause",
            "Reasonable time relationship, unlikely to be attributed to disease/other drugs, positive dechallenge",
            "Reasonable time relationship, could also be explained by disease/other drugs, dechallenge unclear",
            "Time relationship unlikely, disease/other drugs provide plausible explanation",
            "More data needed for proper assessment, or data under examination",
        ],
    })
    st.dataframe(causality_ref, use_container_width=True, hide_index=True)

# =========================================================================
# FOOTER
# =========================================================================
st.markdown("---")
st.caption("Har Qadam Mahfooz | Pharmacovigilance Dashboard — Built for policy planning & strategic decision support. "
            "All simulator figures are illustrative estimates, not validated epidemiological forecasts.")