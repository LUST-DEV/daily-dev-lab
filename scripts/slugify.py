#!/usr/bin/env python3
"""Transforme un titre en slug lisible pour une URL ou un nom de fichier."""

from __future__ import annotations

import argparse
import re
import unicodedata


def slugify(value: str, separator: str = "-") -> str:
    """Return a lowercase ASCII slug built from *value*."""
    normalized = unicodedata.normalize("NFKD", value)
    ascii_text = normalized.encode("ascii", "ignore").decode("ascii")
    words = re.findall(r"[a-zA-Z0-9]+", ascii_text.lower())
    return separator.join(words)


def main() -> None:
    parser = argparse.ArgumentParser(description="Transforme un titre en slug.")
    parser.add_argument("text", nargs="+", help="Texte à transformer")
    parser.add_argument("--separator", default="-", help="Séparateur entre les mots")
    args = parser.parse_args()

    if not args.separator:
        parser.error("le séparateur ne peut pas être vide")

    print(slugify(" ".join(args.text), args.separator))


if __name__ == "__main__":
    main()
