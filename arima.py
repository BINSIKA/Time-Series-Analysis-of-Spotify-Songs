import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA
from sklearn.metrics import mean_absolute_error, mean_squared_error
import numpy as np

# Load combined dataset
df = pd.read_csv("processed_all.csv", parse_dates=["released_date"])

for lang in df["language"].unique():
    print(f"🔮 ARIMA Forecasting for {lang} songs...")

    # Select time series for this language
    ts = df[df["language"] == lang].set_index("released_date")["popularity"].dropna()

    # Train-test split (last 30 days as test)
    train, test = ts[:-30], ts[-30:]

    # Fit ARIMA model (p,d,q) = (5,1,0) as starting point
    model = ARIMA(train, order=(5,1,0))
    model_fit = model.fit()

    # Forecast next 30 days
    forecast = model_fit.forecast(steps=30)

    # --- Plot results ---
    plt.figure(figsize=(12,6))
    plt.plot(train.index, train, label="Train")
    plt.plot(test.index, test, label="Test", color="orange")
    plt.plot(test.index, forecast, label="Forecast", color="red", linestyle="--")
    plt.title(f"ARIMA Forecast - {lang}")
    plt.xlabel("Date")
    plt.ylabel("Popularity")
    plt.legend()
    plt.grid(True)
    plt.show()

    # --- Evaluation ---
    mae = mean_absolute_error(test, forecast)
    rmse = np.sqrt(mean_squared_error(test, forecast))
    print(f"✅ {lang} ARIMA Forecast -> MAE: {mae:.2f}, RMSE: {rmse:.2f}\n")
