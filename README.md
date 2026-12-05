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

