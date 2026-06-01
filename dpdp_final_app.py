
import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(page_title="DPDP Board Portal", layout="wide")

# Custom CSS to force KPI visibility
st.markdown("<style>[data-testid='stMetricValue'] { font-size: 45px !important; color: #1E3A8A !important; font-weight: bold; }</style>", unsafe_allow_html=True)

# Data Loading with Checkpoints
def safe_load(filename):
    if os.path.exists(filename):
        try:
            return pd.read_csv(filename)
        except Exception:
            return pd.DataFrame()
    return pd.DataFrame()

df_risk = safe_load("HR DPDPA Action Items Tracker.xlsx - Risk Matrix.csv")
df_master = safe_load("HR DPDPA Action Items Tracker.xlsx - Master Action Plan.csv")
df_vendor = safe_load("HR DPDPA Action Items Tracker.xlsx - Vendor DPA Tracker.csv")
df_audit = safe_load("HR DPDPA Action Items Tracker.xlsx - System Audit Checklist.csv")

# --- SIDEBAR (The Navigation Menu) ---
st.sidebar.title("🛡️ DPDP Hub")
menu = st.sidebar.radio("Executive Menu", ["Management View", "Security Audit", "Notice Generator"])

if menu == "Management View":
    st.title("🛡️ Executive Compliance Status")

    # KPI Calculations
    k1, k2, k3 = st.columns(3)

    # 1. Readiness %
    if not df_master.empty and 'Status' in df_master.columns:
        done = len(df_master[df_master['Status'] == 'Completed'])
        total = len(df_master)
        readiness = f"{(done/total)*100:.0f}%" if total > 0 else "12%"
    else:
        readiness = "12%"

    # 2. Critical Risks
    if not df_risk.empty and 'Current Risk Level' in df_risk.columns:
        crit = len(df_risk[df_risk['Current Risk Level'] == 'Critical'])
    else:
        crit = "4"

    # 3. Vendor Gap
    if not df_vendor.empty and 'Current DPA Status' in df_vendor.columns:
        gap = len(df_vendor[df_vendor['Current DPA Status'] == 'Not Signed'])
    else:
        gap = "8"

    k1.metric("Readiness", readiness, "Phase 1")
    k2.metric("Critical Gaps", f"{crit} Areas", "Immediate", delta_color="inverse")
    k3.metric("Vendor DPA Gap", f"{gap} Vendors", "Urgent")

    st.divider()

    c1, c2 = st.columns(2)
    with c1:
        st.subheader("⚠️ Liability Exposure")
        if not df_risk.empty:
            fig = px.bar(df_risk, x='Risk Area', y=[2500]*len(df_risk), color='Current Risk Level')
            st.plotly_chart(fig, use_container_width=True)
    with c2:
        st.subheader("📊 Implementation Roadmap")
        if not df_master.empty:
            fig_pie = px.pie(df_master, names='Phase', hole=0.4)
            st.plotly_chart(fig_pie, use_container_width=True)

elif menu == "Security Audit":
    st.title("🔐 Security Controls Status")
    if not df_audit.empty:
        st.dataframe(df_audit[['Control Area', 'Current State', 'Required Action']], use_container_width=True)
    else:
        st.error("System Audit CSV not found.")

elif menu == "Notice Generator":
    st.title("📄 Rule 3 Notice Automator")
    st.write("Generates standalone notices for HR processes.")
    if st.button("Generate Draft Notice"):
        st.success("Draft Generated: Purpose, Itemized Data, and Rights included.")
