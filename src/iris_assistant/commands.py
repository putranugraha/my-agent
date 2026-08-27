import re
from dataclasses import dataclass
from enum import StrEnum


class Action(StrEnum):
    PLAY_MUSIC = "play_music"
    REQUEST_MUSIC = "request_music"
    CANCEL = "cancel"
    EXIT = "exit"
    UNKNOWN = "unknown"


@dataclass(frozen=True, slots=True)
class Command:
    action: Action
    query: str = ""


_PLAY_PATTERN = re.compile(
    r"(?:(?:(?:hei|hey|halo)\s+)?iris[,\s]+)?"
    r"(?:(?:tolong|please)\s+)?"
    r"(?:"
    r"putar|putarkan|putarin|puterin|mainkan|play|playin|put\s+on|"
    r"mulai(?:\s+memutar)?|start(?:\s+playing)?|"
    r"(?:(?:aku|gue|saya)\s+)?(?:mau|pengen|ingin)\s+(?:denger|dengarkan|mendengar|mendengarkan)|"
    r"(?:bisakah|dapatkah)\s+(?:aku|saya)\s+(?:denger|dengarkan|mendengar|mendengarkan)|"
    r"i\s+(?:want|wanna)\s+to\s+(?:listen(?:\s+to)?|hear)|"
    r"i(?:\s+would|(?:'|’)d)?\s+like\s+to\s+(?:listen(?:\s+to)?|hear)"
    r")\s+"
    r"(?:me\s+)?"
    r"(?:(?:beberapa|some)\s+)?"
    r"(?:(?:lagu|musik|songs?|music)\s+)?"
    r"(?P<query>.+)$",
    re.IGNORECASE,
)

_CORRECTION_PATTERN = re.compile(
    r"^(?:bukan(?:\s+yang)?[,\s]+)?"
    r"(?:maksudku|maksud saya)\s+"
    r"(?P<query>.+)$",
    re.IGNORECASE,
)

_CHANGE_PATTERN = re.compile(
    r"(?:ganti|ubah)\s+(?:lagu|musik)(?:nya)?"
    r"(?:\s+(?:ke|jadi))?\s+"
    r"(?P<query>.+)$",
    re.IGNORECASE,
)

_OPEN_MUSIC_PATTERN = re.compile(
    r"(?:buka|open)\s+(?:lagu|musik|song|music)\s+(?P<query>.+)$",
    re.IGNORECASE,
)

_EXIT_PHRASES = {
    "keluar",
    "tutup iris",
    "matikan iris",
    "iris keluar",
    "iris berhenti",
}

_CANCEL_PHRASES = {
    "batal",
    "gak jadi",
    "nggak jadi",
    "ga jadi",
    "tidak jadi",
    "udah batal",
}

_SHORT_MUSIC_REQUESTS = {
    "musik",
    "music",
    "musik please",
    "music please",
    "tolong musik",
}

_THINKING_PHRASES = {
    "bentar",
    "sebentar",
    "tunggu",
    "belum tahu",
    "belum tau",
    "aku pikir dulu",
    "mikir dulu",
}

_CASUAL_MUSIC_REQUEST = re.compile(
    r"^(?:(?:(?:hei|hey|halo)\s+)?iris[,\s]+)?"
    r"(?:(?:aku|gue|saya)\s+)?"
    r"(?:mau|pengen|ingin)\s+"
    r"(?:denger|dengarkan|mendengarkan)\s+"
    r"(?:lagu|musik)"
    r"(?:\s+(?:dong|dulu|deh|nih))?$",
    re.IGNORECASE,
)

_TRAILING_FILLERS = {
    "dong",
    "ya",
    "sekarang",
    "please",
    "tolong",
    "deh",
    "nih",
    "dulu",
    "aja",
    "saja",
    "again",
}

_CHROME_SUFFIX = re.compile(r"\s+(?:di|pake|pakai)\s+(?:google\s+)?chrome$", re.IGNORECASE)

_QUERY_CORRECTIONS = (
    (re.compile(r"\bblinding (?:slide|light|life)\b", re.IGNORECASE), "blinding lights"),
)


def parse_command(text: str) -> Command:
    """Ubah transkrip suara menjadi perintah yang dapat dieksekusi."""

    normalized = " ".join(text.strip().lower().split())
    normalized = normalized.strip(".,!? ")

    if normalized in _EXIT_PHRASES:
        return Command(Action.EXIT)

    if normalized in _CANCEL_PHRASES:
        return Command(Action.CANCEL)

    if normalized in _SHORT_MUSIC_REQUESTS:
        return Command(Action.REQUEST_MUSIC)

    if _CASUAL_MUSIC_REQUEST.match(normalized):
        return Command(Action.REQUEST_MUSIC)

    if normalized.startswith(("jangan ", "gak usah ", "ga usah ", "nggak usah ")):
        return Command(Action.CANCEL)

    match = _PLAY_PATTERN.search(normalized)
    if not match:
        match = _CORRECTION_PATTERN.match(normalized)
    if not match:
        match = _CHANGE_PATTERN.search(normalized)
    if not match:
        match = _OPEN_MUSIC_PATTERN.search(normalized)
    if not match:
        return Command(Action.UNKNOWN)

    query = _strip_trailing_fillers(match.group("query"))
    query = _CHROME_SUFFIX.sub("", query).strip()

    for pattern, replacement in _QUERY_CORRECTIONS:
        query = pattern.sub(replacement, query)

    if not query or query in {"lagu", "musik"}:
        return Command(Action.REQUEST_MUSIC)

    return Command(Action.PLAY_MUSIC, query)


def parse_music_reply(text: str) -> Command:
    """Pahami jawaban setelah Iris bertanya judul lagu."""

    command = parse_command(text)
    if command.action != Action.UNKNOWN:
        return command

    normalized = " ".join(text.strip().lower().split()).strip(".,!? ")
    if normalized in _THINKING_PHRASES:
        return Command(Action.REQUEST_MUSIC)

    normalized = re.sub(
        r"^(?:(?:(?:hei|hey|halo)\s+)?iris[,\s]+)?"
        r"(?:(?:kayaknya|mungkin|coba)\s+)?"
        r"(?:(?:yang|lagu|judulnya)\s+)?",
        "",
        normalized,
        flags=re.IGNORECASE,
    )
    normalized = _strip_trailing_fillers(normalized)

    for pattern, replacement in _QUERY_CORRECTIONS:
        normalized = pattern.sub(replacement, normalized)

    if not normalized:
        return Command(Action.REQUEST_MUSIC)
    return Command(Action.PLAY_MUSIC, normalized)


def _strip_trailing_fillers(text: str) -> str:
    words = text.strip().split()
    while words and words[-1].strip(".,!?").lower() in _TRAILING_FILLERS:
        words.pop()
    return " ".join(words).strip(" ,.!?")
