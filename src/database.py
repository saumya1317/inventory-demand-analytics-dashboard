import pandas as pd
import sqlite3
import os

def create_database():

    os.makedirs("outputs", exist_ok=True)

    conn = sqlite3.connect("grocery.db")

    print("Loading CSVs (sample for speed)...")

    orders = pd.read_csv("data/orders.csv", nrows=200000)
    order_products = pd.read_csv("data/order_products__prior.csv", nrows=200000)

    orders.to_sql("orders", conn, if_exists="replace", index=False)
    order_products.to_sql("order_products", conn, if_exists="replace", index=False)

    print("Database created ✅")

    return conn
