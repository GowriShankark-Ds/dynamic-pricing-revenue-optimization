from src.ml_model import train_model
import pandas as pd

# Train the Linear Regression model
model = train_model()
print("Model trained successfully!")

# Sample input: price, competitor_price, season
sample_input = pd.DataFrame({
    "price": [50],
    "competitor_price": [55],
    "season": [1]
})

# Predict demand
predicted_demand = model.predict(sample_input)
print(f"Predicted demand for sample input: {predicted_demand[0]:.2f}")
# -----------------------------
# Step 4: Profit & Optimal Price Engine
# -----------------------------

# Define cost price
cost_price = 50  # replace with your actual cost

# Try different prices to find optimal
price_range = range(40, 101, 5)  # test prices from 40 to 100
best_price = None
max_profit = -float('inf')

for price in price_range:
    # Create sample input for this price
    sample_input = pd.DataFrame({
        "price": [price],
        "competitor_price": [55],  # you can adjust
        "season": [1]  # example season
    })
    
    predicted_demand = model.predict(sample_input)[0]
    
    revenue = price * predicted_demand
    profit = (price - cost_price) * predicted_demand
    
    if profit > max_profit:
        max_profit = profit
        best_price = price

print(f"\nOptimal price: {best_price}")
print(f"Maximum profit at this price: {max_profit:.2f}")
# -----------------------------
# Step 5: Full Dynamic Pricing Simulation
# -----------------------------

import itertools

# Define cost price
cost_price = 50

# Price options
price_options = range(40, 101, 5)  # test prices 40,45,...100
competitor_options = [50, 55, 60]  # multiple competitor prices
promotion_options = [0, 1]  # promotion 0=no, 1=yes

# Store results
results = []

# Loop over all combinations
for price, competitor_price, promotion in itertools.product(price_options, competitor_options, promotion_options):
    sample_input = pd.DataFrame({
        "price": [price],
        "competitor_price": [competitor_price],
        "season": [1],  # example season
    })
    
    predicted_demand = model.predict(sample_input)[0]
    
    revenue = price * predicted_demand
    profit = (price - cost_price) * predicted_demand
    
    results.append({
        "price": price,
        "competitor_price": competitor_price,
        "promotion": promotion,
        "predicted_demand": predicted_demand,
        "revenue": revenue,
        "profit": profit
    })

# Convert to DataFrame
results_df = pd.DataFrame(results)

# Find the row with max profit
best_row = results_df.loc[results_df["profit"].idxmax()]

print("\n--- Full Dynamic Simulation Complete ---")
print(f"Optimal price: {best_row['price']}")
print(f"Competitor price: {best_row['competitor_price']}")
print(f"Promotion: {best_row['promotion']}")
print(f"Predicted demand: {best_row['predicted_demand']:.2f}")
print(f"Revenue: {best_row['revenue']:.2f}")
print(f"Maximum profit: {best_row['profit']:.2f}")