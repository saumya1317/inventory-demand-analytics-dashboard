def make_forecast(model, steps=7):

    print("Forecasting next 7 days...")

    forecast = model.forecast(steps=steps)

    return forecast
