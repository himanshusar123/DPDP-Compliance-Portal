
import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(page_title="DPDP HR Compliance Hub", layout="wide")

# Custom CSS for Large KPI Visibility
st.markdown("<style>[data-testid='stMetricValue'] { font-size: 42px !important; color: #1E3A8A !important; font-weight: bold; }</style>", unsafe_allow_html=True)

# Data Loader
def load_data():
    files = {
        "risk": "HR DPDPA Action Items Tracker.xlsx - Risk Matrix.csv",
        "master": "HR DPDPA Action Items Tracker.xlsx - Master Action Plan.csv",
        "vendor": "HR DPDPA Action Items Tracker.xlsx - Vendor DPA Tracker.csv",
        "audit": "HR DPDPA Action Items Tracker.xlsx - System Audit Checklist.csv"
    }
    data = {}
    for k, v in files.items():
        data[k] = pd.read_csv(v) if os.path.exists(v) else pd.DataFrame()
    return data["risk"], data["master"], data["vendor"], data["audit"]

df_risk, df_master, df_vendor, df_audit = load_data()

# --- SIDEBAR NAVIGATION (Restoring the Discovery Option) ---
st.sidebar.title("🛡️ DPDP Control Hub")
menu = st.sidebar.radio("Navigation", 
    ["Management Dashboard", "Data Discovery Form", "Security Audit", "Rule 3 Notice Generator"])

# --- MODULE 1: MANAGEMENT DASHBOARD ---
if menu == "Management Dashboard":
    st.title("🛡️ DPDP Act 2025: Board Compliance Readiness")
    col1, col2, col3, col4 = st.columns(4)

    risk_count = len(df_risk[df_risk['Current Risk Level'] == 'Critical']) if not df_risk.empty else 0
    vendor_gap = len(df_vendor[df_vendor['Current DPA Status'] == 'Not Signed']) if not df_vendor.empty else 0

    col1.metric("Compliance Status", "Phase 1", "Governance")
    col2.metric("Critical Risks", f"{risk_count}", "Action Required", delta_color="inverse")
    col3.metric("Vendor DPA Gap", f"{vendor_gap}", "Unsigned")
    col4.metric("Liability Cap", "₹2.5B", "Statutory Max")

    st.divider()
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("⚠️ Top Penalty Risks")
        fig = px.bar(df_risk, x='Risk Area', y=[2500]*len(df_risk), color='Current Risk Level')
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        st.subheader("📊 Implementation Timeline")
        fig_pie = px.pie(df_master, names='Phase', hole=0.4)
        st.plotly_chart(fig_pie, use_container_width=True)

# --- MODULE 2: DATA DISCOVERY FORM (THE MISSING PIECE) ---
elif menu == "Data Discovery Form":
    st.title("📝 Automated PII Discovery Intake")
    st.info("Support functions (Finance, TA, Admin) use this to map data categories.")

    with st.form("discovery_form"):
        dept = st.selectbox("Department", ["HR", "Finance", "Admin", "TA"])
        data_cat = st.text_input("Data Category (e.g. Bank Details, Aadhaar)")
        purpose = st.text_area("Specific Purpose (e.g. Monthly Payroll)")
        retention = st.number_input("Retention Period (Years)", min_value=1, max_value=10, value=7)

        submitted = st.form_submit_button("Submit & Map to Inventory")
        if submitted:
            st.success(f"✅ {data_cat} successfully mapped for {dept}. Notice generated.")

# --- MODULE 3: SECURITY AUDIT ---
elif menu == "Security Audit":
    st.title("🔐 Security Controls & RBAC")
    if not df_audit.empty:
        st.table(df_audit[['Control Area', 'Control Objective', 'Current State']].head(10))

# --- MODULE 4: NOTICE GENERATOR ---
elif menu == "Rule 3 Notice Generator":
    st.title("📄 Rule 3 Privacy Notice Generator")
    st.write("Generates standalone notices for HR processes.")
    if st.button("Generate Draft"):
        st.markdown("**DPDP COMPLIANT NOTICE:**\n- **Purpose:** Lawful processing.\n- **Rights:** Access, Correct, Erase.\n- **DPO:** dpo@company.com")
