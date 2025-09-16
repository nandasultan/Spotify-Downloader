import os
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import yt_dlp

# ========================
# SETTING
# ========================
DOWNLOAD_DIR = "downloads"

# Ganti dengan Client ID & Secret Spotify kamu
SPOTIPY_CLIENT_ID = "7b71f8fc0e0542599541566e5f765ad3"
SPOTIPY_CLIENT_SECRET = "097947157f0b43d49423749e248d7852"
PLAYLIST_URL = "https://open.spotify.com/playlist/1o45JAKVMj64bFqTsPhEDa?si=SX2M9cToQ5md_zU0bEovqQ"

# ========================
# SPOTIFY SETUP
# ========================
sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
    client_id=SPOTIPY_CLIENT_ID,
    client_secret=SPOTIPY_CLIENT_SECRET
))

# ========================
# GET TRACKS FROM PLAYLIST
# ========================
def get_tracks(playlist_url):
    results = sp.playlist_tracks(playlist_url)
    tracks = results['items']
    while results['next']:
        results = sp.next(results)
        tracks.extend(results['items'])
    return tracks

# ========================
# MAIN
# ========================
def main():
    if not os.path.exists(DOWNLOAD_DIR):
        os.makedirs(DOWNLOAD_DIR)

    print("📥 Ambil daftar lagu dari Spotify...")
    tracks = get_tracks(PLAYLIST_URL)

    all_songs = []
    for idx, item in enumerate(tracks, start=1):
        track = item['track']
        if track:
            artists = ", ".join([a['name'] for a in track['artists']])
            title = f"{track['name']} {artists}"
            all_songs.append(title)

    # ========================
    # TAMPILKAN DAFTAR LAGU
    # ========================
    print(f"\n🎶 Total lagu ditemukan: {len(all_songs)}\n")
    print("===== 📜 DAFTAR LAGU =====")
    for i, song in enumerate(all_songs, start=1):
        print(f"{i}. {song}")
    print("==========================\n")

    # ========================
    # Download
    # ========================
    success = []
    failed = []

    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': os.path.join(DOWNLOAD_DIR, '%(title)s.%(ext)s'),
        'noplaylist': True,
        'quiet': True,
        'no_warnings': True,
        'ignoreerrors': True,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        for i, song in enumerate(all_songs, start=1):
            safe_name = "".join([c for c in song if c.isalnum() or c in (" ", "-", "_")]).rstrip()
            filepath = os.path.join(DOWNLOAD_DIR, safe_name + ".mp3")

            if os.path.exists(filepath):
                print(f"⏩ SKIP ({i}/{len(all_songs)}) {song}")
                success.append(song)
                continue

            print(f"⬇️ Download ({i}/{len(all_songs)}) {song}")
            try:
                ydl.download([f"ytsearch:{song}"])
                success.append(song)
            except Exception as e:
                print(f"❌ Gagal: {song} -> {e}")
                failed.append(song)

    # ========================
    # REPORT
    # ========================
    print("\n===== 📊 HASIL DOWNLOAD =====")
    print(f"✅ Berhasil: {len(success)} lagu")
    print(f"❌ Gagal: {len(failed)} lagu")

    if failed:
        print("\nDaftar lagu yang gagal:")
        for f in failed:
            print("-", f)

if __name__ == "__main__":
    main()
