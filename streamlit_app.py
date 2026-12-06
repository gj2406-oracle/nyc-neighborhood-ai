import os
import requests
import pandas as pd
import streamlit as st
import plotly.express as px

# Configure the dashboard
st.set_page_config(
    page_title="NYC Neighborhood Reality Check",
    page_icon="🏙️",
    layout="wide"
)

# Connect to the FastAPI backend
API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")

# Dashboard title
st.title("NYC Neighborhood Reality Check")

st.markdown(
    "An AI-powered neighborhood intelligence assistant "
    "using NYC 311 complaint data."
)

st.caption("Data period: November 2026")

# Load available neighborhoods
try:
    response = requests.get(
        f"{API_URL}/neighborhoods",
        timeout=10
    )
    response.raise_for_status()
    neighborhoods = response.json()

except requests.RequestException:
    st.error("Cannot connect to the backend API.")
    st.stop()

# Create neighborhood selection options
options = {
    item["neighborhood"]: item["zip_code"]
    for item in neighborhoods
}

st.subheader("Select Neighborhoods")

col1, col2 = st.columns(2)

with col1:
    area1 = st.selectbox(
        "Neighborhood 1",
        list(options.keys()),
        index=0
    )

with col2:
    area2 = st.selectbox(
        "Neighborhood 2",
        list(options.keys()),
        index=1
    )

# Prevent comparison of the same neighborhood
if area1 == area2:
    st.warning("Please select two different neighborhoods.")
    st.stop()

# Prepare the API request
payload = {
    "zip1": options[area1],
    "zip2": options[area2]
}

# Request comparison data
try:
    response = requests.post(
        f"{API_URL}/compare",
        json=payload,
        timeout=10
    )
    response.raise_for_status()
    data = response.json()

except requests.RequestException:
    st.error("Unable to retrieve comparison data.")
    st.stop()

area1_data = data["neighborhood_1"]
area2_data = data["neighborhood_2"]

# Display total complaint counts
st.divider()
st.subheader("Complaint Overview")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        area1,
        f'{area1_data["total_complaints"]:,}'
    )

with col2:
    st.metric(
        area2,
        f'{area2_data["total_complaints"]:,}'
    )

# Prepare data for visualization
chart_rows = []

for area in [area1_data, area2_data]:
    for item in area["categories"]:
        chart_rows.append({
            "Neighborhood": area["neighborhood"],
            "Category": item["category"],
            "Complaint Count": item["complaint_count"],
            "Percentage": item["percentage"]
        })

chart_df = pd.DataFrame(chart_rows)

# Create an interactive comparison chart
st.subheader("Complaint Category Comparison")

fig = px.bar(
    chart_df,
    x="Category",
    y="Percentage",
    color="Neighborhood",
    barmode="group",
    text="Percentage",
    color_discrete_sequence=["#587B8C", "#C49A85"],
    labels={"Percentage": "Share of Complaints (%)"}
)

fig.update_traces(
    texttemplate="%{text:.1f}%",
    textposition="outside"
)

fig.update_layout(
    legend_title_text="Neighborhood",
    yaxis_range=[0, 110]
)

st.plotly_chart(fig, use_container_width=True)

# Display detailed comparison data
with st.expander("View Detailed Complaint Data"):
    st.dataframe(
        chart_df,
        use_container_width=True,
        hide_index=True
    )

# Generate an AI-powered comparison report
st.divider()
st.subheader("AI Neighborhood Analysis")

st.write(
    "Generate a personalized comparison based on "
    "the selected neighborhoods and complaint data."
)

if st.button("Generate AI Analysis", type="primary"):

    with st.spinner("Generating neighborhood analysis..."):

        try:
            response = requests.post(
                f"{API_URL}/analyze",
                json=payload,
                timeout=120
            )
            response.raise_for_status()
            result = response.json()

            report = result.get("analysis")

            if report:
                st.markdown(report)
            else:
                st.json(result)

            st.caption(
                f'AI Model: {result.get("model", "Gemini")}'
            )

        except requests.RequestException:
            st.error("AI analysis failed. Please try again.")

# Display data limitations
st.divider()
st.subheader("Data Source and Limitations")

st.markdown("""
- Source: [NYC 311 Service Requests](https://data.cityofnewyork.us/d/erm2-nwe9).
- The dataset covers selected ZIP codes in November 2026.
- Complaint counts do not represent crime rates.
- Population size and reporting behavior may differ.
- Complaint categories are based on custom classification rules.
""")
