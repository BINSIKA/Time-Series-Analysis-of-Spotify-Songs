import pandas as pd
import matplotlib.pyplot as plt
from prophet import Prophet

# Load combined dataset with released_date, popularity, language
df = pd.read_csv("processed_all.csv", parse_dates=["released_date"])

for lang in df["language"].unique():
    subset = df[df["language"] == lang]
    # Prepare Prophet-format DataFrame
    ts = subset[["released_date", "popularity"]].rename(columns={
        "released_date": "ds",
        "popularity": "y"
    })

    # Initialize and fit the model
    m = Prophet(yearly_seasonality=True, weekly_seasonality=False, daily_seasonality=False)
    m.fit(ts)

    # Forecast next 30 days
    future = m.make_future_dataframe(periods=30)
    forecast = m.predict(future)

    # Plot forecast
    plt.figure(figsize=(12, 6))
    plt.plot(ts["ds"], ts["y"], label="Historical")
    plt.plot(forecast["ds"], forecast["yhat"], label="Forecast", linestyle="--")
    plt.fill_between(forecast["ds"], forecast["yhat_lower"], forecast["yhat_upper"], 
                     color="gray", alpha=0.2, label="Uncertainty")
    plt.title(f"Popularity Forecast for {lang}")
    plt.xlabel("Date")
    plt.ylabel("Popularity")
    plt.legend()
    plt.grid(True)
    plt.show()

    # Optional: Plot components (trend/seasonality)
    m.plot_components(forecast)
    plt.show()
