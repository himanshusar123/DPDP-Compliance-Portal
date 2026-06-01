
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="DPDP HR Compliance Dashboard", layout="wide")

# Header
st.title("🛡️ DPDP Act 2025: HR Compliance Executive View")
st.markdown("---")

# Load Data
try:
    df_risk = pd.read_csv("HR DPDPA Action Items Tracker.xlsx - Risk Matrix.csv")
    df_master = pd.read_csv("HR DPDPA Action Items Tracker.xlsx - Master Action Plan.csv")
    df_vendor = pd.read_csv("HR DPDPA Action Items Tracker.xlsx - Vendor DPA Tracker.csv")

    # KPI Metrics
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Compliance Status", "Phase 1", "Ongoing")
    c2.metric("Critical Risks", len(df_risk[df_risk['Current Risk Level'] == 'Critical']), "High Priority")
    c3.metric("Vendor DPA Gap", len(df_vendor[df_vendor['Current DPA Status'] == 'Not Signed']), "Action Required")
    c4.metric("Liability Exposure", "₹2.5B", "Max Penalty Cap", delta_color="inverse")

    st.divider()

    # Layout for Board Meeting
    col_l, col_r = st.columns(2)

    with col_l:
        st.subheader("⚠️ Top Penalty Risks")
        # Visualizing Potential Penalty from your Risk Matrix
        fig_risk = px.bar(df_risk, x='Risk Area', y=[2500]*len(df_risk), 
                         color='Current Risk Level', 
                         title="Penalty Exposure (in Million INR)")
        st.plotly_chart(fig_risk, use_container_width=True)

    with col_r:
        st.subheader("📊 Implementation Timeline")
        phase_counts = df_master['Phase'].value_counts().reset_index()
        fig_pie = px.pie(phase_counts, values='count', names='Phase', hole=0.4)
        st.plotly_chart(fig_pie, use_container_width=True)

    st.subheader("📋 Critical Action Items (Master Plan)")
    st.dataframe(df_master[['Phase', 'Action Item', 'Priority', 'Owner', 'Status']].head(10), use_container_width=True)

except Exception as e:
    st.error(f"Error loading files: {e}")
    st.info("Ensure the CSV files are in the same directory as this script.")
