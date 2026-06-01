
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Configuration
st.set_page_config(page_title="DPDP HR Executive Dashboard", layout="wide")

# Custom Styling
st.markdown("""
    <style>
    .main { background-color: #f0f2f6; }
    .stMetric { background-color: #ffffff; padding: 15px; border-radius: 10px; box-shadow: 2px 2px 5px rgba(0,0,0,0.1); }
    </style>
    """, unsafe_allow_html=True)

# Data Loader
@st.cache_data
def load_dpdp_data():
    files = {
        "risk": "HR DPDPA Action Items Tracker.xlsx - Risk Matrix.csv",
        "master": "HR DPDPA Action Items Tracker.xlsx - Master Action Plan.csv",
        "vendor": "HR DPDPA Action Items Tracker.xlsx - Vendor DPA Tracker.csv",
        "audit": "HR DPDPA Action Items Tracker.xlsx - System Audit Checklist.csv"
    }
    data = {}
    for key, name in files.items():
        if os.path.exists(name):
            data[key] = pd.read_csv(name)
        else:
            st.error(f"Missing File: {name}")
            data[key] = None
    return data["risk"], data["master"], data["vendor"], data["audit"]

import os
df_risk, df_master, df_vendor, df_audit = load_dpdp_data()

# Navigation
st.sidebar.title("Compliance Hub")
menu = st.sidebar.radio("Executive Menu", ["Management Board View", "Security Audit & RBAC", "Rule 3 Notice Automator"])

if df_risk is not None:
    if menu == "Management Board View":
        st.title("🛡️ DPDP Act 2025: Board Compliance Readiness")

        # KPI Metrics
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Compliance Status", "Phase 1", "Ongoing")
        c2.metric("Critical Gaps", "2 (Payroll/Medical)", "Immediate Attention", delta_color="inverse")
        c3.metric("Vendor DPA Gap", "100%", "Not Signed")
        c4.metric("Liability Exposure", "₹2.5B", "Max Penalty Cap", delta_color="inverse")

        st.divider()

        l_col, r_col = st.columns(2)
        with l_col:
            st.subheader("⚠️ Top Penalty Risks")
            fig = px.bar(df_risk, x='Risk Area', y=[2500]*len(df_risk), color='Current Risk Level', 
                         title="Financial Exposure (in Million INR)")
            st.plotly_chart(fig, use_container_width=True)

        with r_col:
            st.subheader("📅 Implementation Phase Progress")
            phase_counts = df_master['Phase'].value_counts().reset_index()
            fig_pie = px.pie(phase_counts, values='count', names='Phase', hole=0.4)
            st.plotly_chart(fig_pie, use_container_width=True)

    elif menu == "Security Audit & RBAC":
        st.title("🔐 Security Controls & Access Audit")
        st.info("Focusing on Critical Risk #3 (Payroll Access) and #4 (Encryption).")

        security_items = df_audit[df_audit['Control Area'].str.contains('Access|Encryption|Security', na=False)]
        st.table(security_items[['Control Area', 'Control Objective', 'Current State', 'System/Owner']])

        st.markdown("### 🛑 High-Risk Violation Alert")
        st.warning("**Payroll Access Risk:** Unauthorized HR admins currently have access to salary data. This is a ₹2.5B liability.")

    elif menu == "Rule 3 Notice Automator":
        st.title("📄 Rule 3 Privacy Notice Generator")
        process = st.selectbox("Select Process", ["Recruitment Intake", "Employee Onboarding", "Payroll"])

        if st.button("Generate Draft Notice"):
            st.success(f"Generated Rule 3 Notice for {process}")
            st.markdown(f"""
            **Privacy Notice: {process}**
            - **Itemized Data:** Contact details, Bank info, Medical records.
            - **Specified Purpose:** To facilitate {process} and statutory compliance.
            - **Rights:** Access, Correction, Erasure, Withdrawal.
            - **DPO Contact:** dpo@company.com
            """)
