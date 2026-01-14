import streamlit as st
import pandas as pd

from agents.shipment_agent import ShipmentAgent
from agents.carbon_agent import CarbonAgent
from agents.optimizer_agent import OptimizationAgent


# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="Agentic AI – Sustainable Logistics",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================
# CUSTOM CSS (UI UPGRADE)
# =========================
st.markdown("""
<style>

/* App background */
.main {
    background-color: #0e1117;
    color: #e6e6e6;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #161b22;
    border-right: 1px solid #2c2f36;
}

/* Titles */
h1, h2, h3 {
    color: #00e676;
    font-family: "Segoe UI", sans-serif;
}

/* Subtext */
.subtitle {
    color: #9ca3af;
    font-size: 16px;
}

/* Card style */
.metric-card {
    background: linear-gradient(135deg, #1f2933, #111827);
    padding: 22px;
    border-radius: 18px;
    border: 1px solid #2dd4bf;
    box-shadow: 0 0 18px rgba(45, 212, 191, 0.18);
    margin-bottom: 20px;
}

/* Recommendation text */
.recommend {
    font-size: 22px;
    font-weight: 700;
    color: #00e676;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    border-radius: 14px;
    overflow: hidden;
}

/* Info box */
.stAlert {
    background-color: #0f172a;
    border-left: 4px solid #00e676;
}

/* Slider labels */
.css-1cpxqw2 {
    color: #c7f9cc !important;
}

</style>
""", unsafe_allow_html=True)

# =========================
# HEADER
# =========================
st.title("🌍 Agentic AI for Sustainable Logistics")
st.markdown(
    "<div class='subtitle'>Autonomous multi-agent system for carbon-aware route optimization</div>",
    unsafe_allow_html=True
)
st.markdown("---")

# =========================
# LOAD DATA
# =========================
df = pd.read_csv("data/routes.csv")

# =========================
# SIDEBAR – AGENT CONTROLS
# =========================
st.sidebar.markdown("## ⚙️ Agent Controls")
st.sidebar.markdown(
    "<span style='color:#9ca3af;'>Tune agent priorities in real time</span>",
    unsafe_allow_html=True
)

urgency = st.sidebar.slider(
    "📦 Delivery Urgency Agent",
    0.0, 1.0, 0.5,
    help="Higher value prioritizes faster delivery"
)

carbon_priority = st.sidebar.slider(
    "🌱 Sustainability Priority Agent",
    0.0, 1.0, 0.5,
    help="Higher value prioritizes lower carbon emissions"
)

scenario = st.sidebar.selectbox(
    "🌐 Operating Scenario",
    [
        "Normal Conditions",
        "High Carbon Tax",
        "Port Congestion",
        "Extreme Weather"
    ]
)

# Scenario-based adjustments (agent re-evaluation trigger)
if scenario == "High Carbon Tax":
    carbon_priority = min(1.0, carbon_priority + 0.3)
elif scenario == "Port Congestion":
    urgency = min(1.0, urgency + 0.2)
elif scenario == "Extreme Weather":
    urgency = min(1.0, urgency + 0.3)
    carbon_priority = min(1.0, carbon_priority + 0.2)

# =========================
# INITIALIZE AGENTS
# =========================
shipment_agent = ShipmentAgent(urgency, carbon_priority)
carbon_agent = CarbonAgent()
optimizer_agent = OptimizationAgent()

# =========================
# CARBON ESTIMATION AGENT
# =========================
df["carbon_kg"] = df.apply(
    lambda row: carbon_agent.estimate(row["mode"], row["distance_km"]),
    axis=1
)

# =========================
# OPTIMIZATION AGENT
# =========================
best_route, scored_df = optimizer_agent.optimize(
    df.copy(),
    shipment_agent.get_weights()
)

# =========================
# MAIN DASHBOARD
# =========================
left_col, right_col = st.columns([1.1, 1])

with left_col:
    st.subheader("✅ Optimal Route Recommendation")

    st.markdown(f"""
    <div class="metric-card">
        <span class="recommend">🚀 Recommended Transport Mode: {best_route['mode']}</span><br><br>
        💰 <b>Cost:</b> ${best_route['cost_usd']}<br>
        ⏱️ <b>Delivery Time:</b> {best_route['time_days']} days<br>
        🌱 <b>Carbon Emission:</b> {int(best_route['carbon_kg'])} kg CO₂<br>
        🧭 <b>Route:</b> {best_route['route']}
    </div>
    """, unsafe_allow_html=True)

    st.info(
        "🤖 Agents autonomously re-evaluate all logistics routes whenever priorities or operating conditions change."
    )

with right_col:
    st.subheader("📊 Agent Evaluation Matrix")
    st.markdown(
        "<span class='subtitle'>Comparison of all routes assessed by collaborating agents</span>",
        unsafe_allow_html=True
    )

    st.dataframe(
        scored_df[
            ["route", "mode", "cost_usd", "time_days", "carbon_kg", "final_score"]
        ].sort_values("final_score"),
        use_container_width=True
    )

# =========================
# FOOTER
# =========================
st.markdown("---")
st.caption(
    "Agentic AI Prototype • Demonstrates autonomous decision intelligence for sustainable logistics optimization"
)
