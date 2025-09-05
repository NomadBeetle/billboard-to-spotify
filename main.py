import requests
from bs4 import BeautifulSoup
import spotipy
from spotipy import SpotifyOAuth
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Get credentials from .env
CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")
REDIRECT_URI = os.getenv("REDIRECT_URI")
SPOTIFY_USERNAME = os.getenv("SPOTIFY_USERNAME")

# Initialize Spotify client
sp = spotipy.Spotify(
    auth_manager=SpotifyOAuth(
        scope="playlist-modify-private",
        redirect_uri=REDIRECT_URI,
        client_id=CLIENT_ID,
        client_secret=CLIENT_SECRET,
        show_dialog=True,
        cache_path="token.txt",
        username=SPOTIFY_USERNAME
    )
)

# Ask user for date
date_text = input("Which year do you want to travel to? Format: YYYY-MM-DD: ")
date_list = date_text.split("-")

# Billboard URL
URL = f"https://www.billboard.com/charts/hot-100/{date_text}/"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36"
}

# Fetch Billboard page
response = requests.get(URL, headers=headers)
if response.status_code != 200:
    print(f"Error fetching Billboard page! Status Code: {response.status_code}")
    exit()

# Parse songs
soup = BeautifulSoup(response.text, "html.parser")
root_tags = soup.find_all("li", class_="lrv-u-width-100p a-chart-result-item-container")
songs = [tag.find("h3", id="title-of-a-story").get_text().strip() for tag in root_tags]

# Create new playlist
playlist_name = f"{date_text} Billboard 100"
new_playlist = sp.user_playlist_create(user=SPOTIFY_USERNAME, name=playlist_name, public=False)
playlist_id = new_playlist["id"]

# Find Spotify URIs
song_uris = []
for song in songs:
    result = sp.search(q=f"track:{song} year:{date_list[0]}", type="track")
    try:
        uri = result["tracks"]["items"][0]["uri"]
        song_uris.append(uri)
    except IndexError:
        print(f"Skipped: {song} (not found on Spotify)")

# Add songs to playlist
sp.playlist_add_items(playlist_id=playlist_id, items=song_uris)
print(f"Successfully created playlist '{playlist_name}' with {len(song_uris)} songs!")
