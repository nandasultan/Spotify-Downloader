# 🎵 Spotify Playlist Downloader (YouTube Mirror)

Downloader ini adalah tool sederhana untuk mengunduh semua lagu dari playlist **Spotify** ke dalam bentuk file **MP3** dengan kualitas terbaik.  
Lagu-lagu akan dicari di **YouTube** melalui [yt-dlp](https://github.com/yt-dlp/yt-dlp), kemudian di-convert otomatis ke format audio `.mp3`.

> ⚡ Berbeda dengan downloader Spotify biasa yang hanya bisa ambil **100 lagu pertama**, tool ini sudah mendukung pengambilan **lebih dari 100 lagu** (tested dengan playlist 300+ lagu).  

---

## ✨ Fitur Utama
- 🔥 **Download playlist Spotify tanpa limit 100 lagu**  
- 🎶 Otomatis cari lagu via YouTube & convert ke MP3  
- 📁 Auto skip lagu yang sudah ada (resume download tanpa mulai ulang)  
- 📊 Menampilkan daftar lagu sebelum proses download dimulai  
- ✅ Laporan akhir: jumlah berhasil & gagal  

---

## 📦 Persiapan

### 1. Clone Repository
```bash
git clone https://github.com/USERNAME/spotify-downloader.git
cd spotify-downloader
```

### 2. Buat Aplikasi di Spotify Developer
1. Masuk ke [Spotify Developer Dashboard](https://developer.spotify.com/dashboard).  
2. Login dengan akun Spotify kamu.  
3. Klik **Create App** → beri nama bebas (misalnya: `Spotify Downloader`).  
4. Salin **Client ID** dan **Client Secret**.  
5. Masukkan ke dalam file `downloader.py`:
   ```python
   SPOTIPY_CLIENT_ID = "CLIENT_ID_KAMU"
   SPOTIPY_CLIENT_SECRET = "CLIENT_SECRET_KAMU"
   ```

### 3. Install Dependencies
Pastikan sudah terinstall **Python 3.9+**.  
Kemudian jalankan:
```bash
pip install spotipy yt-dlp
```

### 4. Install FFmpeg
- **Windows**: download dari [FFmpeg.org](https://ffmpeg.org/download.html) atau versi build [gyan.dev](https://www.gyan.dev/ffmpeg/builds/).  
  - Extract, lalu tambahkan folder `bin/` ke `PATH` environment.  
- **Mac/Linux**:  
  ```bash
  brew install ffmpeg     # Mac
  sudo apt install ffmpeg # Ubuntu/Debian
  ```

---

## 🚀 Cara Menjalankan
1. Buka file `downloader.py`, ubah `PLAYLIST_URL` sesuai link playlist Spotify kamu:
   ```python
   PLAYLIST_URL = "https://open.spotify.com/playlist/xxxxxxx"
   ```
2. Jalankan script:
   ```bash
   python downloader.py
   ```
3. Script akan menampilkan daftar lagu dari playlist.  
4. Setelah itu proses download dimulai → hasil tersimpan di folder `downloads/`.

---

## 📊 Catatan
- Script ini **tidak benar-benar mengambil file dari Spotify**, tapi **mencocokkan judul & artis** ke YouTube, lalu mendownload audio terbaik.  
- Playlist Spotify default hanya menampilkan **100 lagu per request** → script ini otomatis **melakukan pagination** hingga semua lagu (300+, dst) berhasil diambil.  
- Jika ada lagu yang gagal ditemukan di YouTube, akan ditampilkan di bagian laporan.  
- File yang sudah ada tidak akan di-download ulang (auto skip).  

---

## ⚖️ Disclaimer
Tool ini dibuat untuk **keperluan pribadi**.  
Harap gunakan secara bijak dan sesuai hukum hak cipta yang berlaku di negara masing-masing.
