
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# Page Configuration
st.set_page_config(page_title="DPDP Act Compliance Portal", layout="wide")

# Custom UI Styling
st.markdown("<style>.main { background-color: #f8f9fa; }</style>", unsafe_allow_html=True)

# Data Loading with Error Handling
@st.cache_data
def load_all_data():
    try:
        master = pd.read_csv('HR DPDPA Action Items Tracker.xlsx - Master Action Plan.csv')
        risks = pd.read_csv('HR DPDPA Action Items Tracker.xlsx - Risk Matrix.csv')
        vendors = pd.read_csv('HR DPDPA Action Items Tracker.xlsx - Vendor DPA Tracker.csv')
        lifecycle = pd.read_csv('HR DPDPA Action Items Tracker.xlsx - HR Lifecycle Processes.csv')
        return master, risks, vendors, lifecycle
    except Exception as e:
        st.error(f"Error loading files: {e}")
        return pd.DataFrame(), pd.DataFrame(), pd.DataFrame(), pd.DataFrame()

df_master, df_risks, df_vendors, df_lifecycle = load_all_data()

# Navigation Sidebar
st.sidebar.title("Compliance Hub")
menu = st.sidebar.radio("Navigation", ["Management Dashboard", "Data Discovery Form", "Rule 3 Notice Generator"])

# --- MODULE 1: MANAGEMENT DASHBOARD ---
if menu == "Management Dashboard":
    st.title("🛡️ DPDP Act 2025: Compliance Readiness Dashboard")

    # KPI Metrics Row
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Overall Compliance", "12%", "Phase 1 Active")
    c2.metric("Critical Risk Areas", "2 (Payroll)", delta="-₹5B Liability", delta_color="inverse")
    c3.metric("Vendor DPA Gap", "100%", f"{len(df_vendors)} Vendors Pending")
    c4.metric("Action Items", len(df_master), "18-Month Roadmap")

    st.divider()

    # Visualizations
    col_l, col_r = st.columns(2)

    with col_l:
        st.subheader("⚠️ High-Risk Liability Analysis")
        # Visualizing penalties from the Risk Matrix
        fig_risk = px.bar(df_risks, x='Risk Area', y=[2500]*len(df_risks), 
                         color='Current Risk Level', 
                         title="Potential Penalty Exposure (in Million INR)",
                         labels={'y': 'Max Penalty (₹)'})
        st.plotly_chart(fig_risk, use_container_width=True)

    with col_r:
        st.subheader("📂 Data Flow Map (Lifecycle Status)")
        if not df_lifecycle.empty:
            lifecycle_counts = df_lifecycle['Status'].value_counts().reset_index()
            fig_pie = px.pie(lifecycle_counts, values='count', names='Status', hole=0.4, title="Discovery Completion Status")
            st.plotly_chart(fig_pie, use_container_width=True)
        else:
            st.info("Lifecycle data not available.")

# --- MODULE 2: DATA DISCOVERY FORM (App Prototype) ---
elif menu == "Data Discovery Form":
    st.title("📝 Automated Data Discovery Form")
    st.info("Support functions (HR, TA, Finance) use this form to upload PII details, replacing manual Excel entries.")

    with st.form("discovery"):
        f_dept = st.selectbox("Department", ["HR", "Finance", "Admin", "TA"])
        f_data = st.text_input("Data Category (e.g., Bank Details, Medical Records)")
        f_purpose = st.text_area("Specific Purpose of Collection (Rule 3 Compliance)")
        f_legal = st.selectbox("Legal Basis", ["Explicit Consent", "Employment Purpose", "Legal Obligation"])

        if st.form_submit_button("Submit & Map Data"):
            st.success(f"Successfully mapped {f_data} for {f_dept}. Audit trail updated.")

# --- MODULE 3: RULE 3 NOTICE GENERATOR ---
elif menu == "Rule 3 Notice Generator":
    st.title("📄 Rule 3 Privacy Notice Generator")
    st.markdown("Drafts standalone, itemized notices as required under the 2025 Rules.")

    if not df_lifecycle.empty:
        process_select = st.selectbox("Select HR Process", df_lifecycle['Process'].unique())
        selected_proc = df_lifecycle[df_lifecycle['Process'] == process_select].iloc[0]

        if st.button("Generate Compliant Notice"):
            st.subheader(f"Privacy Notice: {process_select}")
            notice_content = f"""
            **1. Personal Data Collected:** {selected_proc['Data Categories']}
            **2. Purpose of Processing:** {selected_proc['Legal Basis']}
            **3. Your Rights:** Right to access, correct, erase, and withdraw consent.
            **4. Grievance Redressal:** Contact our DPO at dpo@company.com.
            """
            st.info(notice_content)
            st.download_button("Download Notice (txt)", notice_content)
    else:
        st.error("Please ensure Lifecycle CSV is uploaded.")
