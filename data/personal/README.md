# Dataset personal Iris

`commands.jsonl` menyimpan contoh perintah yang benar-benar muncul saat Iris
diuji. Setiap baris memiliki bentuk:

```json
{"text":"puterin lagu Payphone","action":"play_music","query":"payphone","source":"trial"}
```

Nilai `action` yang didukung saat ini:

- `play_music`
- `request_music`
- `cancel`
- `exit`
- `unknown`

Simpan transkrip hanya setelah pemilik Iris menyetujuinya. Jangan menyimpan
audio, password, cookie, token, atau percakapan yang tidak terkait perintah.

