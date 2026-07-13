import streamlit as st

# Global page configuration
st.set_page_config(
    page_title="Demand Intelligence System",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("📊 End-to-End Sales Forecasting & Demand Intelligence System")
st.markdown("---")

st.markdown("""
### Welcome to the Retail Demand Control Center
This interactive dashboard translates complex historical sales data, time-series forecasting models, 
and machine learning clustering into actionable supply chain insights. Use the sidebar to navigate 
through different analytical layers:

* **📈 Sales Overview:** Deep dive into historical KPIs, regional distributions, and seasonal revenue trends.
* **🔮 Forecast Explorer:** Run real-time forward-looking predictions using our top-performing forecasting engine.
* **🚨 Anomaly Report:** Audit unusual operational spikes or drops to separate regular demand from systemic shocks.
* **📦 Product Demand Segments:** Review automated ML clustering to optimize inventory holding and replenishment strategies.

---
""")

# Quick Business KPI Summary Matrix Placeholder
st.subheader("💡 System Operational Status")
col1, col2, col3 = st.columns(3)
col1.metric(label="Active Forecasting Engine", value="Facebook Prophet")
col2.metric(label="Inventory Optimization Segments", value="4 Clusters Available")
col3.metric(label="Deployment Status", value="Production-Ready", delta="Stable")