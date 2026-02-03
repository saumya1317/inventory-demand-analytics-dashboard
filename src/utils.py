import matplotlib.pyplot as plt
import pandas as pd
import os

os.makedirs("outputs", exist_ok=True)

def save_forecast_csv(forecast):

    df = pd.DataFrame({
        "date": range(1, len(forecast)+1),
        "forecast": forecast
    })

    df.to_csv("outputs/next_week_predictions.csv", index=False)

    print("Saved predictions CSV ✅")


def plot_forecast(history, forecast):

    plt.figure(figsize=(10,5))
    plt.plot(history[-100:], label="History")
    plt.plot(range(len(history), len(history)+len(forecast)), forecast, label="Forecast")
    plt.legend()

    plt.savefig("outputs/forecast.png")
    plt.close()

    print("Saved forecast plot ✅")
