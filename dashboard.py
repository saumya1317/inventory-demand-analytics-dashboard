import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ------------------------------------------------
# Page config
# ------------------------------------------------
st.set_page_config(
    page_title="Grocery Demand Analytics",
    layout="wide"
)

st.title("🛒 Grocery Demand Forecast Dashboard")
st.caption("Inventory Planning & Demand Analytics")

# ------------------------------------------------
# Load data
# ------------------------------------------------
try:
    forecast = pd.read_csv("outputs/next_week_predictions.csv")
except:
    st.error("⚠️ Run `python main.py` first to generate outputs.")
    st.stop()

forecast.columns = ["date", "forecast"]
forecast["date"] = pd.to_datetime(forecast["date"])

# ------------------------------------------------
# KPI SECTION
# ------------------------------------------------
st.subheader("📊 Key Metrics")

k1, k2, k3, k4 = st.columns(4)

k1.metric("Total Demand (7 days)", int(forecast["forecast"].sum()))
k2.metric("Avg Daily Demand", int(forecast["forecast"].mean()))
k3.metric("Peak Demand", int(forecast["forecast"].max()))
k4.metric("Min Demand", int(forecast["forecast"].min()))

st.divider()

# ------------------------------------------------
# FORECAST GRAPH (COMPACT + CENTERED)
# ------------------------------------------------
st.subheader("📈 Demand Forecast")

left, center, right = st.columns([1, 3, 1])

with center:
    fig, ax = plt.subplots(figsize=(7, 2.8))  # 👈 compact size

    ax.plot(
        forecast["date"],
        forecast["forecast"],
        marker="o"
    )

    ax.set_title("Next 7 Days Forecast")
    ax.set_xlabel("")
    ax.set_ylabel("Orders")

    plt.xticks(rotation=45)

    st.pyplot(fig, use_container_width=False)

st.divider()

# ------------------------------------------------
# REORDER LOGIC
# ------------------------------------------------
st.subheader("📦 Inventory Recommendation")

forecast["recommended_stock"] = (forecast["forecast"] * 1.10).round().astype(int)

st.dataframe(
    forecast,
    use_container_width=True,
    height=260  # 👈 keeps table compact
)

st.success("Recommended stock includes 10% safety buffer")

# ------------------------------------------------
# DOWNLOAD BUTTON
# ------------------------------------------------
csv = forecast.to_csv(index=False).encode()

st.download_button(
    label="⬇ Download Forecast CSV",
    data=csv,
    file_name="next_week_predictions.csv",
    mime="text/csv"
)
