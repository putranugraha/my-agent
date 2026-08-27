from pathlib import Path
from unittest.mock import Mock, patch

from iris_assistant.music import MusicService


def test_existing_chrome_does_not_force_profile() -> None:
    service = MusicService("Profile 2")
    service._chrome = Path("chrome.exe")
    service._is_chrome_running = Mock(return_value=True)

    with patch("iris_assistant.music.subprocess.Popen") as popen:
        assert service._open_url("https://example.com") is True

    popen.assert_called_once_with(["chrome.exe", "https://example.com"])


def test_closed_chrome_uses_configured_profile() -> None:
    service = MusicService("Profile 2")
    service._chrome = Path("chrome.exe")
    service._is_chrome_running = Mock(return_value=False)

    with patch("iris_assistant.music.subprocess.Popen") as popen:
        assert service._open_url("https://example.com") is True

    popen.assert_called_once_with(
        [
            "chrome.exe",
            "--profile-directory=Profile 2",
            "https://example.com",
        ]
    )
