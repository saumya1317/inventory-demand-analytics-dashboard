from statsmodels.tsa.statespace.sarimax import SARIMAX

def train_sarima(series):
    print("Training SARIMA model...")

    model = SARIMAX(
        series,
        order=(1, 1, 1),
        seasonal_order=(1, 1, 1, 7)  # weekly seasonality
    )

    results = model.fit()

    print("Model trained ✅")

    return results
