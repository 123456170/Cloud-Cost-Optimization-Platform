import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(page_title="Cloud Cost Optimizer", layout="wide")

st.title("☁️ Cloud Cost Optimization Platform")
st.write("Analyze simulated AWS/Azure usage and discover cost-saving opportunities.")

# -----------------------------
# Simulated Data
# -----------------------------
np.random.seed(42)

services = [
    "EC2 Compute",
    "S3 Storage",
    "RDS Database",
    "Lambda Functions",
    "Azure VMs",
    "Blob Storage"
]

df = pd.DataFrame({
    "Service": np.random.choice(services, 100),
    "Usage Hours": np.random.randint(10, 720, 100),
    "Cost ($)": np.random.randint(20, 2000, 100),
    "Utilization (%)": np.random.randint(5, 100, 100)
})

# -----------------------------
# Sidebar Filters
# -----------------------------
st.sidebar.header("🔎 Filters")
service_filter = st.sidebar.multiselect("Select Services", services, default=services)

filtered_df = df[df["Service"].isin(service_filter)]

# -----------------------------
# Overview Metrics
# -----------------------------
col1, col2, col3 = st.columns(3)

col1.metric("Total Cost ($)", f"{filtered_df['Cost ($)'].sum():,.0f}")
col2.metric("Avg Utilization (%)", f"{filtered_df['Utilization (%)'].mean():.1f}%")
col3.metric("Resources Tracked", len(filtered_df))

st.divider()

# -----------------------------
# Visualization
# -----------------------------
st.subheader("📊 Cost Distribution by Service")

fig = px.bar(
    filtered_df.groupby("Service")["Cost ($)"].sum().reset_index(),
    x="Service",
    y="Cost ($)",
    color="Service"
)

st.plotly_chart(fig, use_container_width=True)

# -----------------------------
# Optimization Logic
# -----------------------------
st.subheader("💡 Cost Optimization Insights")

def generate_insights(data):
    insights = []

    low_util = data[data["Utilization (%)"] < 30]
    high_cost = data[data["Cost ($)"] > 1500]

    if not low_util.empty:
        insights.append(
            f"⚠️ {len(low_util)} resources have <30% utilization. Consider downsizing or stopping idle instances."
        )

    if not high_cost.empty:
        insights.append(
            f"💸 {len(high_cost)} high-cost resources detected. Review instance types or storage tiers."
        )

    if data["Cost ($)"].sum() > 50000:
        insights.append(
            "🔥 Overall spending is high. Consider reserved instances or savings plans."
        )

    if not insights:
        insights.append("✅ Your cloud usage looks optimized!")

    return insights

for i in generate_insights(filtered_df):
    st.info(i)

# -----------------------------
# Data Table
# -----------------------------
st.subheader("📄 Raw Usage Data")
st.dataframe(filtered_df, use_container_width=True)

# -----------------------------
# Download
# -----------------------------
csv = filtered_df.to_csv(index=False).encode("utf-8")
st.download_button("⬇️ Download Report", csv, "cloud_usage_report.csv", "text/csv")