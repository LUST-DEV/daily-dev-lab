#!/usr/bin/env python3
"""Affiche quelques statistiques sur un fichier texte."""

from __future__ import annotations

import argparse
from pathlib import Path


def analyze(text: str) -> dict[str, int]:
    words = text.split()
    return {
        "characters": len(text),
        "lines": len(text.splitlines()),
        "words": len(words),
        "reading_minutes": max(1, round(len(words) / 200)) if words else 0,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyse rapidement un fichier texte.")
    parser.add_argument("file", type=Path, help="Chemin vers le fichier à analyser")
    args = parser.parse_args()

    try:
        text = args.file.read_text(encoding="utf-8")
    except FileNotFoundError:
        parser.error(f"fichier introuvable : {args.file}")
    except UnicodeDecodeError:
        parser.error("le fichier doit être encodé en UTF-8")

    stats = analyze(text)
    print(f"Fichier            : {args.file}")
    print(f"Lignes             : {stats['lines']}")
    print(f"Mots               : {stats['words']}")
    print(f"Caractères         : {stats['characters']}")
    print(f"Lecture estimée    : {stats['reading_minutes']} min")


if __name__ == "__main__":
    main()
