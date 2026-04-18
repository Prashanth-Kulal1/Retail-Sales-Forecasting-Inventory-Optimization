import numpy as np

def calculate_safety_stock(std_dev, lead_time=5):
    return 1.65 * std_dev * np.sqrt(lead_time)

def calculate_reorder_point(avg_demand, safety_stock, lead_time=5):
    return (avg_demand * lead_time) + safety_stock