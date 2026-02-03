"""
Main pipeline

Flow:
CSV → SQLite (SQL analytics) → KPIs → SARIMA → Forecast → Save outputs
"""

from src.database import create_database
from src.sql_queries import get_daily_demand, get_kpis
from src.model import train_sarima
from src.forecast import make_forecast
from src.utils import save_forecast_csv, plot_forecast


def main():

    print("\n========== Grocery Demand Forecasting ==========\n")

    # ---------------------------------
    # Step 1: Create SQLite DB
    # ---------------------------------
    conn = create_database()

    # ---------------------------------
    # Step 2: SQL Analytics
    # ---------------------------------
    print("\nRunning SQL analytics...")

    daily = get_daily_demand(conn)
    get_kpis(conn)

    # ---------------------------------
    # Step 3: Train SARIMA
    # ---------------------------------
    model = train_sarima(daily)

    # ---------------------------------
    # Step 4: Forecast
    # ---------------------------------
    forecast = make_forecast(model, steps=7)

    print("\nNext 7-day demand forecast:")
    print(forecast)

    # ---------------------------------
    # Step 5: Save results
    # ---------------------------------
    save_forecast_csv(forecast)
    plot_forecast(daily, forecast)

    # ---------------------------------
    # Step 6: Business logic
    # ---------------------------------
    reorder_qty = forecast * 1.1
    print("\nRecommended reorder quantity (10% buffer):")
    print(reorder_qty)

    print("\n✅ Done! Check outputs folder.\n")


if __name__ == "__main__":
    main()
