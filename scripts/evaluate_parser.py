"""Ukur cakupan parser Iris terhadap dataset MASSIVE play_music."""

from __future__ import annotations

from collections import Counter

from iris_assistant.commands import Action, parse_command
from iris_assistant.dataset import iter_massive_play_music


def main() -> None:
    totals: Counter[str] = Counter()
    recognized: Counter[str] = Counter()
    missed_examples: dict[str, list[str]] = {}

    for row in iter_massive_play_music():
        locale = str(row["locale"])
        text = str(row["text"])
        totals[locale] += 1
        command = parse_command(text)

        if command.action in {Action.PLAY_MUSIC, Action.REQUEST_MUSIC}:
            recognized[locale] += 1
        elif len(missed_examples.setdefault(locale, [])) < 10:
            missed_examples[locale].append(text)

    for locale in sorted(totals):
        coverage = recognized[locale] / totals[locale] * 100
        print(f"{locale}: {recognized[locale]}/{totals[locale]} ({coverage:.1f}%)")
        if missed_examples.get(locale):
            print("  Contoh yang belum dipahami:")
            for text in missed_examples[locale]:
                print(f"  - {text}")


if __name__ == "__main__":
    main()
