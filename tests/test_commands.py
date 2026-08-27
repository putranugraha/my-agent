import pytest

from iris_assistant.commands import Action, Command, parse_command, parse_music_reply


@pytest.mark.parametrize(
    ("spoken", "expected"),
    [
        (
            "putar lagu The Weeknd",
            Command(Action.PLAY_MUSIC, "the weeknd"),
        ),
        (
            "Iris putarin Blinding Lights dong",
            Command(Action.PLAY_MUSIC, "blinding lights"),
        ),
        (
            "Putar lagu The Weeknd Blinding Slide",
            Command(Action.PLAY_MUSIC, "the weeknd blinding lights"),
        ),
        (
            "Hey Iris, play Starboy di Chrome",
            Command(Action.PLAY_MUSIC, "starboy"),
        ),
        (
            "tolong mainkan musik Bruno Mars sekarang",
            Command(Action.PLAY_MUSIC, "bruno mars"),
        ),
        (
            "matikan Iris",
            Command(Action.EXIT),
        ),
        (
            "Iris aku mau denger lagu dong",
            Command(Action.REQUEST_MUSIC),
        ),
        (
            "putarin lagu dong",
            Command(Action.REQUEST_MUSIC),
        ),
        (
            "Puterin lagu Payphone",
            Command(Action.PLAY_MUSIC, "payphone"),
        ),
        (
            "kalau gitu puterin lagu Payphone",
            Command(Action.PLAY_MUSIC, "payphone"),
        ),
        (
            "cara ganti lagu yaudah puterin lagu Payphone",
            Command(Action.PLAY_MUSIC, "payphone"),
        ),
        (
            "bukan yang maksudku yang dari Rusia versi Inggris",
            Command(Action.PLAY_MUSIC, "yang dari rusia versi inggris"),
        ),
        (
            "ganti lagunya jadi Payphone",
            Command(Action.PLAY_MUSIC, "payphone"),
        ),
        (
            "saya ingin mendengar lagu Payphone",
            Command(Action.PLAY_MUSIC, "payphone"),
        ),
        (
            "I want to listen to Payphone",
            Command(Action.PLAY_MUSIC, "payphone"),
        ),
        (
            "play me Payphone please",
            Command(Action.PLAY_MUSIC, "payphone"),
        ),
        (
            "put on some Coldplay",
            Command(Action.PLAY_MUSIC, "coldplay"),
        ),
        (
            "I would like to listen to pop music please",
            Command(Action.PLAY_MUSIC, "pop music"),
        ),
        (
            "dapatkah saya mendengar lagu Tulus",
            Command(Action.PLAY_MUSIC, "tulus"),
        ),
        (
            "buka lagu dari Samsons",
            Command(Action.PLAY_MUSIC, "dari samsons"),
        ),
        (
            "music please",
            Command(Action.REQUEST_MUSIC),
        ),
    ],
)
def test_parse_supported_commands(spoken: str, expected: Command) -> None:
    assert parse_command(spoken) == expected


@pytest.mark.parametrize(
    "spoken",
    [
        "buka notepad",
        "bagaimana cuaca hari ini",
        "",
    ],
)
def test_parse_unknown_commands(spoken: str) -> None:
    assert parse_command(spoken) == Command(Action.UNKNOWN)


@pytest.mark.parametrize(
    ("spoken", "expected"),
    [
        ("Kayaknya Starboy deh", Command(Action.PLAY_MUSIC, "starboy")),
        ("yang Blinding Slide", Command(Action.PLAY_MUSIC, "blinding lights")),
        ("bentar", Command(Action.REQUEST_MUSIC)),
        ("belum tau", Command(Action.REQUEST_MUSIC)),
        ("nggak jadi", Command(Action.CANCEL)),
        ("matikan Iris", Command(Action.EXIT)),
    ],
)
def test_parse_music_reply(spoken: str, expected: Command) -> None:
    assert parse_music_reply(spoken) == expected
