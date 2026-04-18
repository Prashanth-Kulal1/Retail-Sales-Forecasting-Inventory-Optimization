import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# -------------------------------
# 🎨 PAGE CONFIG
# -------------------------------
st.set_page_config(
    page_title="Retail Analytics Dashboard",
    layout="wide"
)

# -------------------------------
# 🎨 CUSTOM STYLING (IMPORTANT)
# -------------------------------
st.markdown("""
<style>
.main {
    background-color: #0e1117;
}
.metric-card {
    background-color: #1c1f26;
    padding: 20px;
    border-radius: 12px;
    text-align: center;
    box-shadow: 0px 2px 10px rgba(0,0,0,0.3);
}
.metric-card h2 {
    color: #00d4ff;
}
</style>
""", unsafe_allow_html=True)

# -------------------------------
# 🏪 HEADER
# -------------------------------
st.title("🛒 Retail Sales Forecasting & Inventory Optimization")

st.markdown("""
### 📊 Smart Retail Decision System  
Forecast Demand • Optimize Inventory • Prevent Stockouts
""")

# -------------------------------
# ⚙️ SIDEBAR
# -------------------------------
st.sidebar.markdown("""
# 🛒 RetailAI Pro  
### 📊 Smart Retail Dashboard

**Modules:**
- Forecasting
- Inventory Optimization
- Alerts System

---
""")

lead_time = st.sidebar.slider("Select Lead Time (days)", 1, 15, 5)
current_stock = st.sidebar.slider("Current Stock Level", 0, 500, 300)

# -------------------------------
# 📂 LOAD DATA
# -------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("data/raw/sales.csv")
    df['date'] = pd.to_datetime(df['date'])
    return df

df = load_data()
forecast_df = pd.read_csv("outputs/forecast.csv")
inventory_df = pd.read_csv("outputs/inventory_plan.csv")

# 👇 ADD HERE (REPLACE OLD GRAPHS)

# -------------------------------
# 📊 COMPACT DASHBOARD CHARTS
# -------------------------------
st.subheader("📊 Sales & Forecast Overview")

col1, col2 = st.columns(2)

df_last = df.tail(60)

with col1:
    fig1, ax1 = plt.subplots(figsize=(5, 3))
    ax1.plot(df_last['date'], df_last['sales'])
    ax1.set_title("Sales Trend (Last 60 Days)")
    ax1.tick_params(axis='x', rotation=45)
    ax1.grid(True)
    plt.tight_layout()
    st.pyplot(fig1)

with col2:
    fig2, ax2 = plt.subplots(figsize=(5, 3))
    ax2.plot(forecast_df['forecasted_sales'])
    ax2.set_title("30-Day Forecast")
    ax2.grid(True)
    plt.tight_layout()
    st.pyplot(fig2)

# -------------------------------
# 📦 INVENTORY CALCULATIONS
# -------------------------------
avg = inventory_df['avg_daily_demand'][0]
std = inventory_df['std_dev_demand'][0]

safety_stock = 1.65 * std * np.sqrt(lead_time)
reorder_point = (avg * lead_time) + safety_stock

# -------------------------------
# 📦 KPI CARDS (UPGRADED)
# -------------------------------
st.subheader("📦 Inventory Optimization")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div class="metric-card">
        <h4>Average Demand</h4>
        <h2>{avg:.2f}</h2>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="metric-card">
        <h4>Safety Stock</h4>
        <h2>{safety_stock:.2f}</h2>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="metric-card">
        <h4>Reorder Point</h4>
        <h2>{reorder_point:.2f}</h2>
    </div>
    """, unsafe_allow_html=True)

# -------------------------------
# 📊 BUSINESS INSIGHTS (VERY IMPORTANT)
# -------------------------------
st.subheader("📊 Business Insights")

st.info(f"""
- Average daily demand: **{avg:.2f} units**
- Demand variability: **{std:.2f}**
- Safety stock ensures ~95% service level
- Reorder point: **{reorder_point:.2f} units**
""")

# -------------------------------
# 📋 TABLE
# -------------------------------
st.subheader("📋 Inventory Table")

table = pd.DataFrame({
    "Metric": ["Average Demand", "Std Dev", "Safety Stock", "Reorder Point"],
    "Value": [avg, std, safety_stock, reorder_point]
})

st.dataframe(table, width='stretch')

# -------------------------------
# 🚨 ALERT SYSTEM (UPGRADED)
# -------------------------------
st.subheader("🚨 Reorder Alert")

if current_stock <= reorder_point:
    st.error(f"⚠️ Reorder Required! Current Stock ({current_stock}) is below Reorder Point ({reorder_point:.2f})")
else:
    st.success(f"✅ Stock is Healthy (Current: {current_stock})")

# -------------------------------
# FOOTER
# -------------------------------
st.markdown("---")
st.markdown("Built for Retail Analytics Portfolio 🚀")