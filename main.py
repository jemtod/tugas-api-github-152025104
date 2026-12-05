"""GitHub Profile Viewer menggunakan GitHub REST API."""

from urllib.parse import quote

import requests


API_BASE_URL = "https://api.github.com"


def ambil_user(username):
    """Ambil data profil publik GitHub; kembalikan None jika gagal."""
    username = username.strip()
    if not username:
        return None

    url = f"{API_BASE_URL}/users/{quote(username, safe='')}"
    try:
        response = requests.get(url, timeout=10)
        if response.status_code != 200:
            return None

        data = response.json()
    except (requests.RequestException, ValueError):
        return None

    return data if isinstance(data, dict) else None
