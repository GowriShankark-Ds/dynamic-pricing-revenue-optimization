import streamlit as st
import pandas as pd
from src.ml_model import train_model

# -----------------------------
# Streamlit Dynamic Pricing App
# -----------------------------

st.title("🔥 Dynamic Pricing & Profit Optimization Engine 🔥")

# Train model once
model = train_model()

# Sidebar inputs
st.sidebar.header("Input Market Scenario")
price_input = st.sidebar.slider("Your Product Price", 40, 100, 50)
competitor_price_input = st.sidebar.slider("Competitor Price", 40, 100, 55)
promotion_input = st.sidebar.selectbox("Promotion Active?", [0, 1])
season_input = st.sidebar.selectbox("Season Peak?", [0, 1])

# Prepare input for ML model
input_df = pd.DataFrame({
    "price": [price_input],
    "competitor_price": [competitor_price_input],
    "season": [season_input]
})

# Predict demand
predicted_demand = model.predict(input_df)[0]

# Calculate revenue & profit
cost_price = 50  # example cost
revenue = price_input * predicted_demand
profit = (price_input - cost_price) * predicted_demand

# Show results
st.subheader("💰 Predicted Results")
st.write(f"Predicted demand: {predicted_demand:.2f} units")
st.write(f"Revenue: ${revenue:.2f}")
st.write(f"Profit: ${profit:.2f}")

# Dynamic simulation: try multiple prices for optimal
price_options = range(40, 101, 5)
results = []

for price in price_options:
    input_df = pd.DataFrame({
        "price": [price],
        "competitor_price": [competitor_price_input],
        "season": [season_input]
    })
    pred_demand = model.predict(input_df)[0]
    rev = price * pred_demand
    prof = (price - cost_price) * pred_demand
    results.append({
        "price": price,
        "predicted_demand": pred_demand,
        "revenue": rev,
        "profit": prof
    })

results_df = pd.DataFrame(results)
best_row = results_df.loc[results_df["profit"].idxmax()]

st.subheader("🚀 Optimal Price Analysis")
st.write(f"Optimal price: {best_row['price']}")
st.write(f"Predicted demand at optimal price: {best_row['predicted_demand']:.2f}")
st.write(f"Revenue at optimal price: ${best_row['revenue']:.2f}")
st.write(f"Maximum profit: ${best_row['profit']:.2f}")

st.line_chart(results_df.set_index("price")[["profit", "revenue"]])