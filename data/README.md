# Data Iris

Folder ini menyimpan dataset referensi dan dataset personal Iris. Jangan simpan
rekaman mikrofon, token, cookie, atau informasi login di sini.

## MASSIVE 1.1

Sumber resmi:
`https://amazon-massive-nlu-dataset.s3.amazonaws.com/amazon-massive-dataset-1.1.tar.gz`

Subset yang disimpan di `massive/v1.1/`:

- `id-ID.jsonl`: 16.521 contoh Bahasa Indonesia.
- `en-US.jsonl`: 16.521 contoh Bahasa Inggris.
- `LICENSE`, `NOTICE.md`, dan `CITATION.md`: informasi lisensi dan atribusi.

MASSIVE digunakan sebagai referensi intent dan slot umum. Contoh personal tetap
diperlukan untuk slang, campuran Indonesia-Inggris, kesalahan transkripsi, dan
gaya bicara pemilik Iris.

Subset `play_music` yang dipakai untuk evaluasi parser dapat dibuat ulang dengan:

```powershell
python scripts/prepare_datasets.py
python scripts/evaluate_parser.py
```

## Personal

Dataset personal akan ditempatkan di `personal/`. Hanya simpan transkrip yang
memang disetujui untuk menjadi contoh pembelajaran.
