import pandas as pd
import matplotlib.pyplot as plt

# Load the combined dataset
df = pd.read_csv("processed_all.csv", parse_dates=["released_date"])

# --- 1. Line Plot: Daily Popularity by Language ---
plt.figure(figsize=(12, 6))
for lang in df["language"].unique():
    subset = df[df["language"] == lang]
    plt.plot(subset["released_date"], subset["popularity"], label=f"{lang} Daily")
    plt.plot(subset["released_date"], subset["popularity_ma7"], linestyle="--", label=f"{lang} 7-Day Avg")

plt.title("Tamil vs Malayalam Song Popularity Over Time")
plt.xlabel("Date")
plt.ylabel("Popularity (0–100)")
plt.legend()
plt.grid(True)
plt.show()


# --- 2. Rolling Average Comparison ---
plt.figure(figsize=(12, 6))
for lang in df["language"].unique():
    subset = df[df["language"] == lang]
    plt.plot(subset["released_date"], subset["popularity_ma7"], label=f"{lang} 7-Day Avg")

plt.title("Trend Comparison: Tamil vs Malayalam")
plt.xlabel("Date")
plt.ylabel("7-Day Moving Average Popularity")
plt.legend()
plt.grid(True)
plt.show()


# --- 3. Average Popularity by Language ---
avg_popularity = df.groupby("language")["popularity"].mean()

plt.figure(figsize=(8, 5))
avg_popularity.plot(kind="bar", color=["orange", "green"])
plt.title("Average Popularity by Language")
plt.ylabel("Popularity (0–100)")
plt.show()
