import os
import pandas as pd
from dotenv import load_dotenv
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials

# Load Spotify credentials
load_dotenv()
sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
    client_id=os.getenv("SPOTIPY_CLIENT_ID"),
    client_secret=os.getenv("SPOTIPY_CLIENT_SECRET")
))

# Example artist (you can replace with any Tamil artist link)
artist_url = "https://open.spotify.com/artist/4zCH9qm4R2DADamUHMCa6O"  # Arijit Singh (replace with Tamil artist ID)
artist_id = artist_url.split("/")[-1].split("?")[0]

# Get top 10 tracks in India
top_tracks = sp.artist_top_tracks(artist_id, country="IN")["tracks"]

# File to save results
file = "artist_top_tracks_india.csv"

# Load or create dataset
if os.path.exists(file):
    df = pd.read_csv(file)
else:
    df = pd.DataFrame(columns=["date", "track_name", "popularity"])

# Current date
today = pd.Timestamp.today().strftime("%Y-%m-%d")

# Collect popularity for each track
records = []
for t in top_tracks:
    records.append({
        "date": today,
        "track_name": t["name"],
        "popularity": t["popularity"]
    })
    print(f"🇮🇳 {t['name']} → Popularity {t['popularity']}")

# Append new records
df = pd.concat([df, pd.DataFrame(records)])
df.to_csv(file, index=False)

print(f"\n✅ Saved {len(records)} Indian top tracks for {today}")
