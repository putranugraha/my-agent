"""Siapkan subset kecil MASSIVE yang relevan untuk Iris.

Jalankan dari root project:
    python scripts/prepare_datasets.py
"""

from __future__ import annotations

import json
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SOURCE_DIR = PROJECT_ROOT / "data" / "massive" / "v1.1"
OUTPUT_PATH = PROJECT_ROOT / "data" / "processed" / "massive_play_music.jsonl"
LOCALES = ("id-ID", "en-US")


def prepare() -> dict[str, int]:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    counts: dict[str, int] = {}

    with OUTPUT_PATH.open("w", encoding="utf-8", newline="\n") as output:
        for locale in LOCALES:
            source_path = SOURCE_DIR / f"{locale}.jsonl"
            if not source_path.is_file():
                raise FileNotFoundError(f"Dataset tidak ditemukan: {source_path}")

            count = 0
            with source_path.open(encoding="utf-8") as source:
                for line in source:
                    row = json.loads(line)
                    if row.get("intent") != "play_music":
                        continue

                    compact = {
                        "source": "amazon_massive_1.1",
                        "source_id": row["id"],
                        "locale": locale,
                        "intent": "play_music",
                        "text": row["utt"],
                        "annotated_text": row["annot_utt"],
                        "partition": row["partition"],
                    }
                    output.write(json.dumps(compact, ensure_ascii=False) + "\n")
                    count += 1

            counts[locale] = count

    return counts


def main() -> None:
    counts = prepare()
    print(f"Dataset dibuat: {OUTPUT_PATH}")
    for locale, count in counts.items():
        print(f"  {locale}: {count} contoh play_music")
    print(f"  total: {sum(counts.values())} contoh")


if __name__ == "__main__":
    main()

