# Iris Assistant

Iris adalah MVP asisten suara desktop untuk Windows. Tekan `Ctrl+Space`, ucapkan
perintah musik dalam Bahasa Indonesia, lalu Iris akan mencari video pertama dan
membukanya di Google Chrome.

Iris tidak mengunci keyboard atau mouse dan tidak menggerakkan pointer secara
otomatis.

## Kemampuan versi 0.1

- Merekam satu perintah dari mikrofon setelah hotkey ditekan.
- Memberi ruang sekitar 1,5 detik untuk jeda berpikir sebelum menganggap ucapan
  selesai, dengan batas satu sesi bicara 20 detik.
- Mengubah suara Bahasa Indonesia menjadi teks melalui Google Speech Recognition.
- Memahami beberapa variasi perintah `putar lagu <judul atau artis>`.
- Mencari hasil pertama di YouTube dan membukanya langsung di Chrome.
- Memberikan balasan dengan suara yang tersedia di Windows.

## Struktur project

```text
AI_Agent/
├── pyproject.toml
├── README.md
├── .gitignore
├── src/
│   └── iris_assistant/
│       ├── __init__.py
│       ├── __main__.py
│       ├── app.py       # mengatur alur utama
│       ├── commands.py  # memahami kalimat
│       ├── config.py    # pengaturan aplikasi
│       ├── music.py     # mencari dan membuka musik
│       └── speech.py    # mikrofon, STT, dan suara Iris
└── tests/
    └── test_commands.py
```

## Persiapan di Windows

Project ini ditujukan untuk Python 3.11 sampai 3.13. Di komputer ini, perintah
`python` sudah mengarah ke Python 3.13.

Buka PowerShell di folder project, kemudian buat virtual environment:

```powershell
python -m venv .venv
```

Aktifkan environment tersebut:

```powershell
.\.venv\Scripts\Activate.ps1
```

Jika PowerShell menolak script aktivasi, jalankan sekali untuk terminal yang
sedang terbuka:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Instal Iris beserta alat pengujiannya:

```powershell
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

## Menjalankan Iris

Pastikan virtual environment masih aktif, lalu jalankan:

```powershell
iris
```

Alternatifnya:

```powershell
python -m iris_assistant
```

Setelah tulisan `Iris siap` muncul:

1. Tekan `Ctrl+Space` sekali.
2. Tunggu bunyi pendek.
3. Ucapkan, misalnya, `putar lagu Blinding Lights dari The Weeknd`.
4. Tunggu Iris mencari dan membuka videonya di Chrome.

Kamu juga boleh meminta musik tanpa langsung menentukan judul:

```text
Kamu : Iris, putarin lagu dong.
Iris : Mau denger lagu apa?
```

Pikirkan dulu lagunya. Setelah siap, tekan `Ctrl+Space` lagi dan cukup ucapkan
judul atau artisnya, misalnya `Kayaknya Starboy deh`. Ucapkan `batal` atau
`nggak jadi` jika berubah pikiran.

Tekan `Ctrl+C` di terminal untuk mematikan Iris. Kamu juga dapat menekan hotkey
dan mengucapkan `matikan Iris`.

## Menjalankan tes

Tes parser tidak menggunakan mikrofon dan tidak membuka Chrome:

```powershell
pytest
```

## Catatan privasi dan batasan

- Transkripsi versi ini membutuhkan internet dan mengirim rekaman perintah ke
  Google Speech Recognition.
- Hasil pertama YouTube belum tentu merupakan versi lagu yang kamu inginkan.
- Jika Chrome sudah berjalan, Iris membuka tab pada instance Chrome yang aktif
  dan tidak memaksa jendela profil baru.
- Hotkey global mungkin tidak tertangkap oleh beberapa game yang berjalan sebagai
  administrator atau memakai sistem anti-cheat.
- Autoplay dapat ditahan oleh pengaturan Chrome atau YouTube.
- Kualitas suara Iris bergantung pada voice pack yang terpasang di Windows.

Versi berikutnya dapat menambahkan wake word lokal `Iris`, kontrol volume,
perintah pause/resume, dan speech-to-text offline setelah MVP ini stabil.

## Dataset bahasa

Subset Amazon MASSIVE 1.1 untuk `id-ID` dan `en-US` tersedia di
`data/massive/v1.1/`. Lihat `data/README.md` untuk sumber, jumlah data, lisensi,
dan aturan penyimpanan dataset personal.

Siapkan ulang subset dan ukur cakupan parser dengan:

```powershell
python scripts/prepare_datasets.py
python scripts/evaluate_parser.py
```

## Memilih profil Chrome saat Chrome masih tertutup

Buka `chrome://version` pada profil musik dan lihat bagian terakhir dari
`Profile Path`, misalnya `Profile 8`. Setelah dipastikan, isi pengaturan berikut
di `src/iris_assistant/config.py`:

```python
chrome_music_profile: str | None = "Profile 8"
```

Pengaturan itu hanya dipakai jika belum ada proses Chrome. Jika Chrome sudah
terbuka, Iris tidak membuka jendela profil tersebut lagi dan hanya mengirim URL
ke Chrome yang sedang aktif.
# my-agent
