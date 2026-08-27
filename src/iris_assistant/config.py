from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Settings:
    """Pengaturan MVP yang aman diubah tanpa menyentuh alur aplikasi."""

    hotkey: str = "<ctrl>+<space>"
    language: str = "id-ID"
    listen_timeout: float = 5.0
    phrase_time_limit: float = 20.0
    # Iris baru menganggap ucapan selesai setelah hening selama durasi ini.
    pause_threshold: float = 1.5
    ambient_noise_duration: float = 0.6
    speech_rate: int = 165
    youtube_search_limit: int = 1
    # Isi dengan nama folder dari chrome://version, misalnya "Profile 2".
    # Profil ini hanya dipakai jika belum ada Chrome yang sedang berjalan.
    chrome_music_profile: str | None = "Profile 8"


SETTINGS = Settings()
