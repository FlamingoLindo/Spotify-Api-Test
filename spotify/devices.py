"""_summary_
    """

import requests
from spotify.connect import get_oauth2


def available_devices():
    """_summary_

    Returns:
        _type_: _description_
    """
    token = get_oauth2()
    access_token = token["access_token"]
    response = requests.get(
        "https://api.spotify.com/v1/me/player/devices",
        headers={"Authorization": f"Bearer {access_token}"},
        timeout=1
    )
    return [device["id"] for device in response.json()["devices"]]
