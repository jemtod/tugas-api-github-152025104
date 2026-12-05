# GitHub Profile Viewer

Program Python sederhana untuk mengambil data profil dan repositori publik dari GitHub REST API.

## Identitas

- Nama: `Azzam Badiuzzaman`
- NIM: `152025104`

## Persiapan

Pastikan Python 3 sudah terpasang. Buat dan aktifkan virtual environment, lalu pasang dependensi:

```bash
python -m venv venv
```

Linux/macOS:

```bash
source venv/bin/activate
```

Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

Pasang pustaka yang dibutuhkan:

```bash
pip install -r requirements.txt
```

## Menjalankan program

```bash
python main.py
```

Masukkan username GitHub saat diminta. Program menampilkan login, nama, jumlah repo publik, followers, following, tanggal pembuatan akun, dan maksimal lima repo publik pertama beserta bahasanya.

Program memakai endpoint `https://api.github.com/users/<username>` untuk profil dan `/repos` untuk daftar repo. Setiap permintaan memiliki timeout 10 detik. Jika username tidak ditemukan atau permintaan gagal, program menampilkan pesan dan berhenti dengan aman.

## Screenshot

Contoh hasil program setelah dijalankan dengan username `octocat`:

![Hasil GitHub Profile Viewer](screenshots/hasil-program.png)

Teks output yang sama tersedia di `screenshots/hasil-program.txt`.

## Riwayat commit

Berikut hasil `git log --oneline` setelah empat commit implementasi awal:

```text
f6d9a94 feat: list public repositories
aadb240 feat: display GitHub profile details
68db103 feat: fetch GitHub profile
926e608 chore: initialize project files
```

Untuk melihat riwayat terbaru, jalankan:

```bash
git log --oneline
```

## Mengirim perubahan ke GitHub

Jika branch `main` di remote sudah memiliki perubahan terbaru, tarik dahulu sebelum push:

```bash
git pull --rebase origin main
git push origin main
```

Untuk push pertama ke repo yang masih kosong:

```bash
git push -u origin main
```
