from bs4 import BeautifulSoup
import requests
import spotipy

SPOTIFY_CLIENT_ID = "your client id"
SPOTIFY_CLIENT_SECRET = "your spotify slient secret"
SPOTIFY_USERNAME = "your spotify username"

date = input("Which day do you want to travel to in YYYY-MM-DD format?\n")

URL = f"https://www.billboard.com/charts/hot-100/{date}"
header = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
                        "Chrome/142.0.0.0 Safari/537.36"}

response = requests.get(url=URL, headers=header)
webpage = response.text

soup = BeautifulSoup(webpage, "html.parser")
song_names_spans = soup.select("li ul li h3")
song_names = [song.getText().strip() for song in song_names_spans]


scope = "playlist-modify-private"

sp = spotipy.Spotify(auth_manager=spotipy.oauth2.SpotifyOAuth(
    scope=scope,
    client_id=SPOTIFY_CLIENT_ID,
    client_secret=SPOTIFY_CLIENT_SECRET,
    redirect_uri="https://example.com",
    show_dialog=True,
    cache_path="token.txt",
    username=SPOTIFY_USERNAME
)
)

user_id = sp.current_user()["id"]

song_urls = []
year = date.split("-")[0]
for song in song_names:
    result = sp.search(q=f"track: {song} year: {year}")
    try:
        uri = result['tracks']['items'][0]['uri']
        song_urls.append(uri)
    except IndexError:
        print(f"This song {song} does not exist in spotify. Skipped.")
playlist = sp.user_playlist_create(user=user_id, name=f"{date} Billboards top 100", public=False)

sp.playlist_add_items(playlist_id=playlist['id'], items=song_urls)
