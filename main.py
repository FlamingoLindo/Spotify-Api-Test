"""a"""
# import json
# from spotify.search_track import search

# track_name = input("What track are you looking for: ")
# results = search(track_name)

# # print(json.dumps(results, indent=2))
# for tracks in results["tracks"]["items"]:
#     print("ID: ", tracks["id"])

#     print("Artist: ", tracks["album"]["artists"][0]["name"])

#     print("Image: ", tracks["album"]["images"]
#           [0]["url"])

#     print("Name: ", tracks["name"])

#     print("Release date: ", tracks["album"]["release_date"])

#     print("Link: ", tracks["external_urls"]["spotify"])
#     print('*'*10, '\n')

from spotify.devices import available_devices

a = available_devices()
print(a)
