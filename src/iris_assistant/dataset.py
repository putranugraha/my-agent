from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Iterator


PROJECT_ROOT = Path(__file__).resolve().parents[2]
PERSONAL_DATASET = PROJECT_ROOT / "data" / "personal" / "commands.jsonl"
MASSIVE_PLAY_MUSIC = PROJECT_ROOT / "data" / "processed" / "massive_play_music.jsonl"


@dataclass(frozen=True, slots=True)
class CommandExample:
    text: str
    action: str
    query: str = ""
    source: str = "personal"


def load_personal_examples(path: Path = PERSONAL_DATASET) -> list[CommandExample]:
    examples: list[CommandExample] = []
    for row in _read_jsonl(path):
        examples.append(
            CommandExample(
                text=row["text"],
                action=row["action"],
                query=row.get("query", ""),
                source=row.get("source", "personal"),
            )
        )
    return examples


def iter_massive_play_music(path: Path = MASSIVE_PLAY_MUSIC) -> Iterator[dict[str, object]]:
    yield from _read_jsonl(path)


def _read_jsonl(path: Path) -> Iterator[dict[str, object]]:
    if not path.is_file():
        return
    with path.open(encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"JSON tidak valid di {path}:{line_number}") from exc
            if not isinstance(row, dict):
                raise ValueError(f"Baris harus berupa object di {path}:{line_number}")
            yield row

