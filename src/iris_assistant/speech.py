from __future__ import annotations

import sys
import threading
from typing import Any

import pyttsx3
import speech_recognition as sr

from iris_assistant.config import Settings


class SpeechError(RuntimeError):
    """Kesalahan yang dapat disampaikan kepada pengguna Iris."""


class SpeechService:
    def __init__(self, settings: Settings) -> None:
        self._settings = settings
        self._recognizer = sr.Recognizer()
        self._recognizer.pause_threshold = settings.pause_threshold
        # SAPI/COM harus dibuat dan dipakai pada thread yang sama. Engine dibuat
        # saat speak() pertama kali berjalan di worker tetap milik Iris.
        self._engine: Any | None = None
        self._tts_lock = threading.Lock()

    def listen(self) -> str:
        """Rekam satu ucapan lalu transkripsikan ke Bahasa Indonesia."""

        try:
            with sr.Microphone() as source:
                self._recognizer.adjust_for_ambient_noise(
                    source,
                    duration=self._settings.ambient_noise_duration,
                )
                audio = self._recognizer.listen(
                    source,
                    timeout=self._settings.listen_timeout,
                    phrase_time_limit=self._settings.phrase_time_limit,
                )
        except sr.WaitTimeoutError as exc:
            raise SpeechError("Aku tidak mendengar ucapan apa pun.") from exc
        except (AttributeError, OSError) as exc:
            raise SpeechError("Mikrofon tidak tersedia atau belum dapat diakses.") from exc

        try:
            return self._recognizer.recognize_google(
                audio,
                language=self._settings.language,
            )
        except sr.UnknownValueError as exc:
            raise SpeechError("Maaf, ucapanmu belum dapat kupahami.") from exc
        except sr.RequestError as exc:
            raise SpeechError("Layanan pengenal suara tidak dapat dihubungi.") from exc

    def speak(self, message: str) -> None:
        print(f"Iris : {message}")
        with self._tts_lock:
            engine = self._get_engine()
            engine.say(message)
            engine.runAndWait()

    def _get_engine(self) -> Any:
        if self._engine is None:
            self._engine = pyttsx3.init()
            self._engine.setProperty("rate", self._settings.speech_rate)
            self._select_preferred_voice(self._engine)
        return self._engine

    @staticmethod
    def _select_preferred_voice(engine: Any) -> None:
        voices = engine.getProperty("voices") or []
        if not voices:
            return

        def score(voice: object) -> int:
            name = str(getattr(voice, "name", "")).lower()
            gender = str(getattr(voice, "gender", "")).lower()
            languages = " ".join(
                SpeechService._decode_language(value)
                for value in (getattr(voice, "languages", []) or [])
            ).lower()

            value = 0
            if "id-id" in languages or "indones" in languages:
                value += 10
            if "female" in gender:
                value += 4
            if any(keyword in name for keyword in ("gadis", "zira", "female")):
                value += 3
            return value

        selected = max(voices, key=score)
        engine.setProperty("voice", selected.id)

    @staticmethod
    def _decode_language(value: object) -> str:
        if isinstance(value, bytes):
            return value.decode(sys.getdefaultencoding(), errors="ignore").lstrip("\x05")
        return str(value)
