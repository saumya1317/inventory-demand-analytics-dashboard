import pandas as pd

def get_daily_demand(conn):

    query = """
    SELECT
        order_id,
        COUNT(*) as orders
    FROM order_products
    GROUP BY order_id
    """

    df = pd.read_sql(query, conn)

    series = df["orders"].astype(float)  # univariate series

    return series


def get_kpis(conn):

    query = """
    SELECT
        COUNT(DISTINCT order_id) as total_orders,
        COUNT(*) as total_items
    FROM order_products
    """

    kpis = pd.read_sql(query, conn)

    print("\n📊 Business KPIs")
    print(kpis)
