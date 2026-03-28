# Main Streamlit dashboard for Bedsore Prevention System - Project Controlling Style


import streamlit as st  # For building the web dashboard
import pandas as pd  # For data manipulation
from data_simulator import generate_patient_data, refresh_patient_data  # Import data functions
from risk_engine import get_risk_score, get_risk_level  # Import risk functions
from alert_system import get_summary_stats  # Import alert functions
from datetime import datetime  # For date handling


# Configure the Streamlit page - set title and layout
st.set_page_config(page_title="Bedsore Prevention", page_icon="🏥", layout="wide", initial_sidebar_state="collapsed")


# Initialize session state for patient data persistence
if "patients_data" not in st.session_state:
    st.session_state.patients_data = generate_patient_data()

if "theme" not in st.session_state:
    st.session_state.theme = "light"


# Theme toggle in top right corner
col_theme = st.columns(5)
with col_theme[4]:
    if st.button("🌓 Toggle Theme", key="theme_btn"):
        st.session_state.theme = "dark" if st.session_state.theme == "light" else "light"
        st.rerun()


# PAGE HEADER
st.markdown('<h1 style="text-align: center; margin-bottom: 0px;">Patient Monitoring Dashboard</h1>', unsafe_allow_html=True)
st.markdown('<p style="text-align: center; color: gray; margin-top: 5px;">Risk Assessment & Prevention System</p>', unsafe_allow_html=True)
st.divider()



# Get current data
df_patients = st.session_state.patients_data
patients_list = df_patients.to_dict('records')
stats = get_summary_stats(patients_list)


# TOP ROW: Details | Metrics | Progress
left_col, middle_col, right_col = st.columns([1, 1.2, 1.2])


# ===== LEFT SECTION: PATIENT DETAILS =====
with left_col:
    st.markdown('<h3 style="border-bottom: 2px solid #1f77b4; padding-bottom: 10px;">Ward Overview</h3>', unsafe_allow_html=True)
    
    # Get ward breakdown
    ward_data = df_patients.groupby('ward').size()
    for ward in ward_data.index:
        ward_patients = df_patients[df_patients["ward"] == ward].to_dict('records')
        high = sum(1 for p in ward_patients if get_risk_level(get_risk_score(p)) == "HIGH")
        med = sum(1 for p in ward_patients if get_risk_level(get_risk_score(p)) == "MEDIUM")
        low = sum(1 for p in ward_patients if get_risk_level(get_risk_score(p)) == "LOW")
        
        st.write(f"**{ward}**")
        st.write(f"  🔴 High: {high} | 🟠 Med: {med} | 🟢 Low: {low}")
        st.write(f"  Total: {len(ward_patients)} patients")
        st.write("")


# ===== MIDDLE SECTION: METRICS =====
with middle_col:
    st.markdown('<h3 style="border-bottom: 2px solid #2ca02c; padding-bottom: 10px;">Key Metrics</h3>', unsafe_allow_html=True)
    
    # Metric row 1
    m1, m2 = st.columns(2)
    with m1:
        st.metric("Total Patients", stats["total_patients"], "")
    with m2:
        high_pct = (stats["high_risk_count"] / stats["total_patients"] * 100) if stats["total_patients"] > 0 else 0
        st.metric("High Risk %", f"{high_pct:.0f}%", f"{stats['high_risk_count']} patients")
    
    # Metric row 2
    m3, m4 = st.columns(2)
    with m3:
        med_pct = (stats["medium_risk_count"] / stats["total_patients"] * 100) if stats["total_patients"] > 0 else 0
        st.metric("Medium Risk %", f"{med_pct:.0f}%", f"{stats['medium_risk_count']} patients")
    with m4:
        low_pct = (stats["low_risk_count"] / stats["total_patients"] * 100) if stats["total_patients"] > 0 else 0
        st.metric("Safe %", f"{low_pct:.0f}%", f"{stats['low_risk_count']} patients")


# ===== RIGHT SECTION: PROGRESS GAUGES =====
with right_col:
    st.markdown('<h3 style="border-bottom: 2px solid #ff7f0e; padding-bottom: 10px;">Progress</h3>', unsafe_allow_html=True)
    
    # Calculate completion percentage (LOW risk as "completed")
    completion_pct = (stats["low_risk_count"] / stats["total_patients"] * 100) if stats["total_patients"] > 0 else 0
    
    # Create gauges using metrics
    g1, g2 = st.columns(2)
    
    with g1:
        # Completion gauge
        st.metric("Completion %", f"{completion_pct:.0f}%", "Low Risk Patients")
    
    with g2:
        # Monitoring Index (opposite of risk)
        at_risk_pct = ((stats["high_risk_count"] * 2 + stats["medium_risk_count"]) / stats["total_patients"] * 100) if stats["total_patients"] > 0 else 0
        monitoring_score = 100 - at_risk_pct
        monitoring_score = max(0, min(100, monitoring_score))  # Clamp between 0-100
        
        st.metric("Safety Index", f"{monitoring_score:.0f}%", "Monitoring Quality")


st.divider()


# ===== BOTTOM SECTION: CHARTS =====
bottom_left, bottom_right = st.columns(2)


# LEFT CHART: Risk Trend by Ward
with bottom_left:
    st.markdown('<h3 style="border-bottom: 2px solid #d62728; padding-bottom: 10px;">Patient Distribution by Ward</h3>', unsafe_allow_html=True)
    
    # Prepare data for stacked chart
    ward_risk_data = []
    for ward in df_patients["ward"].unique():
        ward_patients = df_patients[df_patients["ward"] == ward].to_dict('records')
        high = sum(1 for p in ward_patients if get_risk_level(get_risk_score(p)) == "HIGH")
        medium = sum(1 for p in ward_patients if get_risk_level(get_risk_score(p)) == "MEDIUM")
        low = sum(1 for p in ward_patients if get_risk_level(get_risk_score(p)) == "LOW")
        
        ward_risk_data.append({"Ward": ward, "🔴 High": high, "🟠 Medium": medium, "🟢 Low": low})
    
    df_ward_risk = pd.DataFrame(ward_risk_data)
    # Set Ward as index for proper display
    df_ward_risk = df_ward_risk.set_index("Ward")
    
    # Display stacked bar chart
    st.bar_chart(df_ward_risk)


# RIGHT CHART: Risk Breakdown Summary
with bottom_right:
    st.markdown('<h3 style="border-bottom: 2px solid #9467bd; padding-bottom: 10px;">Risk Breakdown</h3>', unsafe_allow_html=True)
    
    # Create summary statistics
    breakdown_data = {
        "Risk Level": ["🔴 High Risk", "🟠 Medium Risk", "🟢 Safe (Low)"],
        "Count": [stats["high_risk_count"], stats["medium_risk_count"], stats["low_risk_count"]],
        "Percentage": [
            f"{(stats['high_risk_count']/stats['total_patients']*100):.0f}%" if stats["total_patients"] > 0 else "0%",
            f"{(stats['medium_risk_count']/stats['total_patients']*100):.0f}%" if stats["total_patients"] > 0 else "0%",
            f"{(stats['low_risk_count']/stats['total_patients']*100):.0f}%" if stats["total_patients"] > 0 else "0%"
        ]
    }
    
    df_breakdown = pd.DataFrame(breakdown_data)
    st.table(df_breakdown)


st.divider()


# ===== DETAILED PATIENT TABLE =====
st.markdown('<h3 style="border-bottom: 2px solid #1f77b4; padding-bottom: 10px;">Detailed Patient Report</h3>', unsafe_allow_html=True)

detail_data = []
for patient in patients_list:
    risk_score = get_risk_score(patient)
    risk_level = get_risk_level(risk_score)
    detail_data.append({
        "ID": patient["patient_id"],
        "Name": patient["name"],
        "Ward": patient["ward"],
        "Age": patient["age"],
        "Hours": patient["hours_in_position"],
        "Moisture": patient["moisture_level"],
        "Mobility": patient["mobility"],
        "Risk": risk_level,
        "Score": risk_score
    })

df_details = pd.DataFrame(detail_data).sort_values("Score", ascending=False)

# Style the dataframe based on risk level
def color_risk(val):
    if val == "HIGH":
        return "background-color: #FFE6E6"
    elif val == "MEDIUM":
        return "background-color: #FFF4E6"
    else:
        return "background-color: #E6F9E6"

styled_df = df_details.style.map(color_risk, subset=["Risk"])

st.caption(f"Last Updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | Theme: {st.session_state.theme.upper()}")
