from __future__ import annotations

import threading
import time
import winsound
from concurrent.futures import ThreadPoolExecutor

from pynput import keyboard

from iris_assistant.commands import Action, Command, parse_command, parse_music_reply
from iris_assistant.config import SETTINGS
from iris_assistant.music import MusicError, MusicService
from iris_assistant.speech import SpeechError, SpeechService


class IrisAssistant:
    def __init__(self) -> None:
        self._speech = SpeechService(SETTINGS)
        self._music = MusicService(SETTINGS.chrome_music_profile)
        self._busy = threading.Lock()
        self._stop_event = threading.Event()
        self._executor = ThreadPoolExecutor(max_workers=1, thread_name_prefix="iris-worker")
        self._waiting_for_song = False

    def run(self) -> None:
        print("Iris siap.")
        print("Tekan Ctrl+Space untuk bicara, atau Ctrl+C untuk keluar.")

        with keyboard.GlobalHotKeys({SETTINGS.hotkey: self._on_hotkey}) as listener:
            try:
                while not self._stop_event.wait(0.25):
                    pass
            except KeyboardInterrupt:
                print("\nIris dihentikan.")
            finally:
                listener.stop()
                self._executor.shutdown(wait=True, cancel_futures=True)

    def _on_hotkey(self) -> None:
        if not self._busy.acquire(blocking=False):
            return
        self._executor.submit(self._handle_voice_command)

    def _handle_voice_command(self) -> None:
        try:
            winsound.Beep(880, 120)
            print("Mendengarkan...")
            transcript = self._speech.listen()
            print(f"Kamu : {transcript}")

            command = (
                parse_music_reply(transcript)
                if self._waiting_for_song
                else parse_command(transcript)
            )

            if command.action == Action.PLAY_MUSIC:
                self._waiting_for_song = False
                self._play_music(command)
                return

            if command.action == Action.REQUEST_MUSIC:
                if self._waiting_for_song:
                    self._speech.speak("Santai, pikirin dulu aja. Kalau udah tahu, tekan tombolnya lagi.")
                else:
                    self._waiting_for_song = True
                    self._speech.speak("Mau denger lagu apa?")
                    print("Kalau sudah kepikiran, tekan Ctrl+Space lagi dan sebutkan judulnya.")
                return

            if command.action == Action.CANCEL:
                self._waiting_for_song = False
                self._speech.speak("Oke, batal.")
                return

            if command.action == Action.EXIT:
                self._speech.speak("Oke, sampai nanti.")
                self._stop_event.set()
                return

            self._speech.speak("Aku belum nangkep. Coba bilang, Iris, putarin lagu dong.")
        except (SpeechError, MusicError) as exc:
            self._speech.speak(str(exc))
        except Exception as exc:  # pagar terakhir agar proses utama tidak mati
            print(f"Kesalahan tak terduga: {exc}")
            self._speech.speak("Ada masalah yang belum kukenal. Silakan coba lagi.")
        finally:
            time.sleep(0.2)
            self._busy.release()

    def _play_music(self, command: Command) -> None:
        self._speech.speak(f"Oke, bentar ya. Aku cariin {command.query}.")
        title = self._music.play(command.query)
        print(f"Dibuka: {title}")


def main() -> None:
    IrisAssistant().run()
