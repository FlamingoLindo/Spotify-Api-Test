"""a"""
# import json
import time
from spotify.connect import get_oauth2, get_token
from spotify.player import play_new_track, pause_track, skip_track, previous_track
from spotify.devices import available_devices
from spotify.search_track import search
from spotify.queue import get_queue
from spotify.playlist import add_track, get_playlist

oauth2 = get_oauth2()
token = get_token()

# track_name = input("\nWhat track are you looking for: ")
# results = search(track_name, token)

# # print(json.dumps(results, indent=2))

# for tracks in results["tracks"]["items"]:
#     print("ID: ", tracks["id"])
#     print("uri: ", tracks["uri"])

#     print("Artist: ", tracks["album"]["artists"][0]["name"])

#     print("Image: ", tracks["album"]["images"]
#           [0]["url"])

#     print("Name: ", tracks["name"])

#     print("Release date: ", tracks["album"]["release_date"])

#     print("Link: ", tracks["external_urls"]["spotify"])
#     print('*'*10, '\n')


# devices = available_devices(oauth2)
# device_id = devices[0]

# uri = input('\nPlease provide a valid URI: ')

# play_new_track(context_uri=uri,
#                device_id=device_id,
#                oauth2=oauth2)

# time.sleep(5)

# pause_track(oauth2)

# skip_track(oauth2)

# previous_track(oauth2)

# get_queue(oauth2)

uri = input("\nChoose an URI to add to the playlist: ")
a = add_track(oauth2, uri)
print(a)
# spotify:track:17nOJOcPbcl4sKzM2yyYDp
