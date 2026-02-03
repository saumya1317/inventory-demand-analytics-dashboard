import pandas as pd

def load_and_prepare_data():
    print("Loading data...")

    orders = pd.read_csv("data/orders.csv", nrows=200000)
    order_products = pd.read_csv("data/order_products__prior.csv", nrows=200000)

    df = orders.merge(order_products, on="order_id")

    # ❌ remove cumsum completely

    # Create simple sequential daily timeline
    df["date"] = pd.date_range(
        start="2024-01-01",
        periods=len(df),
        freq="min"   # minute level so no overflow
    )

    # aggregate daily
    daily = df.groupby(df["date"].dt.date).size()

    daily.index = pd.to_datetime(daily.index)

    print("Daily demand created ✅")

    return daily
