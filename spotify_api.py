import requests
import spotipy
import json 
import os
from main import date, song_names
from dotenv import load_dotenv
from spotipy.oauth2 import SpotifyClientCredentials,SpotifyOAuth

load_dotenv()

CLIENT_ID = os.environ["CLIENT_ID"]
CLIENT_SECRET = os.environ["CLIENT_SECRET"]

uri_list = []

sp = spotipy.Spotify(auth_manager = SpotifyOAuth(client_id = CLIENT_ID, client_secret = CLIENT_SECRET,
	redirect_uri = "http://127.0.0.1:8000/callback",scope = "playlist-modify-private"))

def find_all_the_songs():
	for song in song_names:
		# print(song)
		result = sp.search(q = f"{song}", limit = 1, type = "track")
		# print(json.dumps(results, indent = 2))
		track_uri = result["tracks"]["items"][0]["uri"] 
		uri_list.append(track_uri)

find_all_the_songs()

my_details = sp.current_user()
user_id = my_details.get("id")

create_playlist = sp.user_playlist_create(user = user_id, name = f"{date} Billboard 100's", public = False, description = "Old vibes of early 20's")

print(create_playlist)
id_playlist = create_playlist.get("id")

add_items = sp.playlist_add_items(playlist_id = id_playlist, items = uri_list, position = None )
print(add_items)



