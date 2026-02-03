def calculate_kpis(daily):
    avg = daily.mean()
    peak = daily.max()
    low = daily.min()

    print("\n📊 Business KPIs")
    print("Average daily demand:", round(avg))
    print("Peak demand:", peak)
    print("Lowest demand:", low)
