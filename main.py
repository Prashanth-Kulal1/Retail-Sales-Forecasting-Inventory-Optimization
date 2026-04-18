from src.data_generator import generate_data
from src.data_preprocessing import load_data, clean_data
from src.feature_engineering import create_features
from src.forecasting import train_model, forecast
from src.inventory import calculate_safety_stock, calculate_reorder_point
from src.visualization import plot_sales, plot_forecast

import pandas as pd
import os

# Create required folders if not exist
os.makedirs("outputs", exist_ok=True)
os.makedirs("images", exist_ok=True)

print("Step 1: Generating dataset...")
generate_data()

print("Step 2: Loading data...")
df = load_data("data/raw/sales.csv")

print("Step 3: Cleaning data...")
df = clean_data(df)

print("Step 4: Feature Engineering...")
df = create_features(df)

print("Step 5: Training Forecast Model...")
model = train_model(df['sales'])

print("Step 6: Generating Forecast...")
future = forecast(model)

# Save forecast
forecast_df = pd.DataFrame({
    "day": range(1, len(future)+1),
    "forecasted_sales": future
})
forecast_df.to_csv("outputs/forecast.csv", index=False)

print("Forecast saved to outputs/forecast.csv")

# Inventory calculations
print("Step 7: Calculating Inventory Metrics...")
std = df['sales'].std()
avg = df['sales'].mean()

ss = calculate_safety_stock(std)
rop = calculate_reorder_point(avg, ss)

# Save inventory results
inventory_df = pd.DataFrame({
    "avg_daily_demand": [avg],
    "std_dev_demand": [std],
    "lead_time_days": [5],
    "safety_stock": [ss],
    "reorder_point": [rop]
})

inventory_df.to_csv("outputs/inventory_plan.csv", index=False)

print("\n--- INVENTORY SUMMARY ---")
print(f"Average Demand: {avg:.2f}")
print(f"Standard Deviation: {std:.2f}")
print(f"Safety Stock: {ss:.2f}")
print(f"Reorder Point: {rop:.2f}")

print("\nInventory plan saved to outputs/inventory_plan.csv")

# Visualization
print("Step 8: Generating Visualizations...")
plot_sales(df)
plot_forecast(future)

print("\nAll tasks completed successfully!")