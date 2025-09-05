# Billboard to Spotify Playlist Generator

Easily create a private Spotify playlist of the Billboard Hot 100 songs from any past date. This project scrapes the Billboard Hot 100 chart and automatically adds the songs to a new playlist in your Spotify account.

---

## Features

* Scrapes **Billboard Hot 100** songs for any given date.
* Automatically creates a **private Spotify playlist**.
* Integrates with **Spotify API** using OAuth authentication.
* Handles missing songs gracefully by skipping them.
* Keeps sensitive credentials secure with a `.env` file.

---

## Demo Workflow

1. Run the script.
2. Enter a date in the format `YYYY-MM-DD` (e.g., `2015-07-20`).
3. The script fetches the Billboard Hot 100 songs for that week.
4. A private Spotify playlist is automatically created and filled with those tracks.

---

## Project Structure

```
billboard-to-spotify/
│── main.py            # Main script
│── .env               # Sensitive API credentials (not tracked by Git)
│── .gitignore         # Files to ignore in Git
│── requirements.txt   # Dependencies
│── README.md          # Project documentation
│── token.txt          # Spotify OAuth token cache (ignored by Git)
```

---

## Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/billboard-to-spotify.git
cd billboard-to-spotify
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Up Spotify API Credentials

1. Go to the [Spotify Developer Dashboard](https://developer.spotify.com/dashboard/).
2. Create a new application.
3. Copy your **Client ID** and **Client Secret**.
4. Set your **Redirect URI** to:

   ```
   http://127.0.0.1:8888
   ```

### 4. Create a `.env` File

Create a `.env` file in the project root:

```env
CLIENT_ID=your_spotify_client_id
CLIENT_SECRET=your_spotify_client_secret
SPOTIFY_USERNAME=your_spotify_username
REDIRECT_URI=http://127.0.0.1:8888
```

### 5. Run the Script

```bash
python main.py
```

Example prompt:

```
Which year do you want to travel to? Format: YYYY-MM-DD: 2015-07-20
```

Your private playlist will now appear in your Spotify account!

---

## Example Output

```
Skipped: Song Title 1 (not found on Spotify)
Skipped: Song Title 2 (not found on Spotify)
Successfully created playlist '2015-07-20 Billboard 100' with 98 songs!
```

---

## Dependencies

* [requests](https://pypi.org/project/requests/)
* [BeautifulSoup4](https://pypi.org/project/beautifulsoup4/)
* [spotipy](https://spotipy.readthedocs.io/)
* [python-dotenv](https://pypi.org/project/python-dotenv/)

Install them all via:

```bash
pip install -r requirements.txt
```
---

## Future Enhancements

* Include **artist names** for more accurate searches.
* Add a **GUI interface** for non-technical users.
* Support for **public playlists**.
* Fetch multiple charts like *Billboard Global 200*.

---

## Author

**Azaan (NomadBeetle)**
[GitHub](https://github.com/NomadBeetle) • [LinkedIn](https://linkedin.com/in/nomadbeetle)
