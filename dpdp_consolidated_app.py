
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="DPDP HR Compliance Portal", layout="wide")

# Custom CSS for a professional board look
st.markdown("<style> .main { background-color: #f5f7f9; } </style>", unsafe_allow_html=True)

# Load Data
@st.cache_data
def load_data():
    actions = pd.read_csv('HR DPDPA Action Items Tracker.xlsx - Master Action Plan.csv')
    risks = pd.read_csv('HR DPDPA Action Items Tracker.xlsx - Risk Matrix.csv')
    vendors = pd.read_csv('HR DPDPA Action Items Tracker.xlsx - Vendor DPA Tracker.csv')
    return actions, risks, vendors

try:
    df_actions, df_risks, df_vendors = load_data()

    # Sidebar Navigation
    st.sidebar.title("Compliance Navigation")
    menu = st.sidebar.radio("Go to", ["Executive Dashboard", "Risk Heatmap", "Action Roadmap", "Rule 3 Notice Generator"])

    if menu == "Executive Dashboard":
        st.title("🛡️ DPDP Act 2025: Board Compliance Overview")

        # Top Level KPIs
        c1, c2, c3, c4 = st.columns(4)
        total_actions = len(df_actions)
        critical_risks = len(df_risks[df_risks['Current Risk Level'] == 'Critical'])
        unsigned_vendors = len(df_vendors[df_vendors['Current DPA Status'] == 'Not Signed'])

        c1.metric("Total Compliance Items", total_actions)
        c2.metric("Critical Gaps", critical_risks, delta="-100%", delta_color="inverse")
        c3.metric("Vendor DPA Gap", unsigned_vendors, "Action Required")
        c4.metric("Liability Exposure", "₹2.5B", "Max Penalty")

        st.divider()

        col_left, col_right = st.columns(2)
        with col_left:
            st.subheader("High-Exposure Risk Areas")
            fig = px.pie(df_risks, names='Current Risk Level', hole=0.5, color='Current Risk Level',
                         color_discrete_map={'Critical':'#d62728', 'High':'#ff7f0e', 'Medium':'#1f77b4'})
            st.plotly_chart(fig, use_container_width=True)

        with col_right:
            st.subheader("Vendor DPA Compliance Status")
            fig_vendor = px.bar(df_vendors, x='Vendor Name', y='Status', color='Status', 
                                title="Vendor Readiness Tracker")
            st.plotly_chart(fig_vendor, use_container_width=True)

    elif menu == "Risk Heatmap":
        st.title("🔥 Risk & Penalty Matrix")
        st.dataframe(df_risks[['Risk Area', 'Current Risk Level', 'Potential Penalty', 'Mitigation Control']], use_container_width=True)

    elif menu == "Action Roadmap":
        st.title("📅 18-Month Compliance Roadmap")
        fig_timeline = px.timeline(df_actions, start="Start Date", end="End Date", y="Action Item", color="Phase",
                                   title="Project Implementation Timeline")
        fig_timeline.update_yaxes(autorange="reversed")
        st.plotly_chart(fig_timeline, use_container_width=True)

    elif menu == "Rule 3 Notice Generator":
        st.title("📄 Rule 3 Privacy Notice Automator")
        st.info("Select a process to generate a DPDP Rules 2025 compliant notice.")
        process = st.selectbox("Select HR Process", ["Recruitment", "Payroll", "Onboarding"])

        if st.button("Generate Draft Notice"):
            st.markdown(f"""
            ### DRAFT PRIVACY NOTICE
            **Purpose:** {process} processing per DPDPA 2025.  
            **Data Principal Rights:** Access, Correction, Erasure, Grievance.  
            **Contact:** DPO@company.com  
            *Note: This notice is itemized and standalone as per Rule 3 requirements.*
            """)

except Exception as e:
    st.error(f"Error loading dashboard: {e}")
    st.info("Check if CSV filenames match and are in the current directory.")
