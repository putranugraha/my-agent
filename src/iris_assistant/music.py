from __future__ import annotations

import os
import subprocess
import webbrowser
from pathlib import Path

from yt_dlp import YoutubeDL
from yt_dlp.utils import DownloadError


class MusicError(RuntimeError):
    """Kesalahan ketika mencari atau membuka musik."""


class MusicService:
    def __init__(self, profile_directory: str | None = None) -> None:
        self._chrome = self._find_chrome()
        self._profile_directory = profile_directory

    def play(self, query: str) -> str:
        """Cari video pertama di YouTube dan buka di browser tanpa mengklik layar."""

        options = {
            "extract_flat": True,
            "noplaylist": True,
            "quiet": True,
            "no_warnings": True,
            "skip_download": True,
        }

        try:
            with YoutubeDL(options) as ydl:
                result = ydl.extract_info(f"ytsearch1:{query}", download=False)
        except DownloadError as exc:
            raise MusicError("Pencarian YouTube gagal. Periksa koneksi internetmu.") from exc

        entries = (result or {}).get("entries") or []
        first = next((entry for entry in entries if entry), None)
        if not first:
            raise MusicError(f'Aku tidak menemukan lagu "{query}".')

        video_id = first.get("id")
        if not video_id:
            raise MusicError("Hasil YouTube tidak mempunyai alamat video yang valid.")

        title = first.get("title") or query
        url = f"https://www.youtube.com/watch?v={video_id}&autoplay=1"
        opened = self._open_url(url)
        if not opened:
            raise MusicError("Chrome tidak berhasil dibuka.")
        return str(title)

    def _open_url(self, url: str) -> bool:
        if self._chrome is None:
            return webbrowser.open_new_tab(url)

        command = [str(self._chrome)]

        # Jangan memaksa profil atau membuat jendela profil lain ketika Chrome
        # sudah hidup. Chrome akan meneruskan URL ke instance yang sedang aktif.
        if not self._is_chrome_running() and self._profile_directory:
            command.append(f"--profile-directory={self._profile_directory}")

        command.append(url)

        try:
            subprocess.Popen(command)
        except OSError:
            return False
        return True

    @staticmethod
    def _find_chrome() -> Path | None:
        candidates = [
            Path(os.environ.get("PROGRAMFILES", "")) / "Google/Chrome/Application/chrome.exe",
            Path(os.environ.get("PROGRAMFILES(X86)", "")) / "Google/Chrome/Application/chrome.exe",
            Path(os.environ.get("LOCALAPPDATA", "")) / "Google/Chrome/Application/chrome.exe",
        ]

        for executable in candidates:
            if executable.is_file():
                return executable
        return None

    @staticmethod
    def _is_chrome_running() -> bool:
        try:
            result = subprocess.run(
                ["tasklist", "/FI", "IMAGENAME eq chrome.exe", "/NH", "/FO", "CSV"],
                capture_output=True,
                text=True,
                check=False,
                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
            )
        except OSError:
            return False
        return '"chrome.exe"' in result.stdout.lower()
