import pandas as pd

def preprocess_csv(input_file, output_file, language):
    df = pd.read_csv(input_file)

    # Detect the date column (normalize to 'released_date')
    if "released_date" in df.columns:
        date_col = "released_date"
    elif "date" in df.columns:
        date_col = "date"
    elif "year" in df.columns:
        date_col = "year"
    else:
        raise ValueError(f"No valid date column found in {input_file}")

    # Rename to 'released_date' for consistency
    df = df.rename(columns={date_col: "released_date"})

    # Convert released_date column to datetime
    df["released_date"] = pd.to_datetime(df["released_date"], errors="coerce")
    df = df.dropna(subset=["released_date"])

    # Handle duplicates (average popularity on same date)
    df = df.groupby("released_date").agg({"popularity": "mean"})

    # Resample to daily frequency
    df = df.resample("D").ffill()

    # Add 7-day moving average
    df["popularity_ma7"] = df["popularity"].rolling(7).mean()

    # Save with consistent date column
    df.to_csv(output_file, index_label="released_date")
    print(f"✅ Preprocessed data saved to {output_file}")

    # Add language column for merging
    df["language"] = language
    return df.reset_index()


if __name__ == "__main__":
    tamil_df = preprocess_csv("Tamil_songs.csv", "processed_Tamil.csv", "Tamil")
    malayalam_df = preprocess_csv("Malayalam_songs.csv", "processed_Malayalam.csv", "Malayalam")

    # Merge into one dataset
    combined_df = pd.concat([tamil_df, malayalam_df], ignore_index=True)
    combined_df.to_csv("processed_all.csv", index=False)
    print("✅ Combined dataset saved to processed_all.csv")
