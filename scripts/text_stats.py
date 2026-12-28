#!/usr/bin/env python3
"""Affiche quelques statistiques sur un fichier texte."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def analyze(text: str, words_per_minute: int = 200) -> dict[str, int]:
    """Return text statistics using the requested reading speed."""
    words = text.split()
    reading_minutes = 0 if not words else max(1, round(len(words) / words_per_minute))
    return {
        "characters": len(text),
        "lines": len(text.splitlines()),
        "words": len(words),
        "reading_minutes": reading_minutes,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyse rapidement un fichier texte.")
    parser.add_argument("file", type=Path, help="Chemin vers le fichier à analyser")
    parser.add_argument(
        "--json", action="store_true", dest="as_json", help="Afficher les statistiques en JSON"
    )
    parser.add_argument(
        "--words-per-minute", type=int, default=200, metavar="N",
        help="Vitesse de lecture utilisée pour l'estimation (défaut : 200)",
    )
    args = parser.parse_args()

    if args.words_per_minute <= 0:
        parser.error("words-per-minute doit être supérieur à zéro")

    try:
        text = args.file.read_text(encoding="utf-8")
    except FileNotFoundError:
        parser.error(f"fichier introuvable : {args.file}")
    except UnicodeDecodeError:
        parser.error("le fichier doit être encodé en UTF-8")

    stats = analyze(text, args.words_per_minute)
    if args.as_json:
        print(json.dumps(stats, ensure_ascii=False, indent=2))
        return

    print(f"Fichier            : {args.file}")
    print(f"Lignes             : {stats['lines']}")
    print(f"Mots               : {stats['words']}")
    print(f"Caractères         : {stats['characters']}")
    print(f"Lecture estimée    : {stats['reading_minutes']} min")


if __name__ == "__main__":
    main()
