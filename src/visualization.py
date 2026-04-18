import matplotlib.pyplot as plt

def plot_sales(df):
    plt.figure(figsize=(10, 5))
    
    plt.plot(df['date'], df['sales'], linewidth=2)
    
    plt.title("📊 Sales Trend Over Time", fontsize=14)
    plt.xlabel("Date")
    plt.ylabel("Sales")
    
    plt.grid(True)
    
    plt.tight_layout()
    plt.savefig("images/sales_trend.png")
    plt.close()


def plot_forecast(forecast):
    plt.figure(figsize=(10, 5))
    
    plt.plot(range(1, len(forecast)+1), forecast, linewidth=2)
    
    plt.title("📈 Sales Forecast (Next 30 Days)", fontsize=14)
    plt.xlabel("Days Ahead")
    plt.ylabel("Forecasted Sales")
    
    plt.grid(True)
    
    plt.tight_layout()
    plt.savefig("images/forecast.png")
    plt.close()