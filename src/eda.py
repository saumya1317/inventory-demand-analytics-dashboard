import matplotlib.pyplot as plt

def plot_daily_demand(daily):
    plt.figure(figsize=(10,5))
    daily.plot()
    plt.title("Daily Grocery Demand")
    plt.savefig("outputs/daily_demand.png")
    plt.close()
