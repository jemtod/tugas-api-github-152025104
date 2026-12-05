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


def ambil_repo(username):
    """Ambil daftar repo publik pengguna; kembalikan None jika gagal."""
    username = username.strip()
    if not username:
        return None

    url = f"{API_BASE_URL}/users/{quote(username, safe='')}/repos"
    try:
        response = requests.get(url, timeout=10)
        if response.status_code != 200:
            return None

        repos = response.json()
    except (requests.RequestException, ValueError):
        return None

    return repos if isinstance(repos, list) else None


def tampilkan_profil(data):
    """Tampilkan informasi utama dari data profil GitHub."""
    print("\n=== Profil GitHub ===")
    fields = (
        ("login", "Username"),
        ("name", "Nama"),
        ("public_repos", "Repositori publik"),
        ("followers", "Followers"),
        ("following", "Following"),
        ("created_at", "Bergabung sejak"),
    )

    for key, label in fields:
        value = data.get(key)
        if value is None or value == "":
            value = "Tidak tersedia"
        print(f"{label}: {value}")


def tampilkan_repo(repos):
    """Tampilkan maksimal lima repo publik pertama."""
    print("\n=== Lima Repo Publik Pertama ===")
    if not repos:
        print("Pengguna ini belum memiliki repo publik.")
        return

    for index, repo in enumerate(repos[:5], start=1):
        nama = repo.get("name") or "Tanpa nama"
        bahasa = repo.get("language") or "Tidak tercantum"
        print(f"{index}. {nama} | Bahasa: {bahasa}")


def main():
    username = input("Masukkan username GitHub: ").strip()
    profil = ambil_user(username)

    if profil is None:
        print("Profil tidak ditemukan atau GitHub API tidak dapat diakses.")
        return

    tampilkan_profil(profil)

    repos = ambil_repo(username)
    if repos is None:
        print("\nDaftar repositori tidak dapat diambil saat ini.")
        return

    tampilkan_repo(repos)


if __name__ == "__main__":
    main()
