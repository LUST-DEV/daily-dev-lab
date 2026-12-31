#!/usr/bin/env python3
"""Valide et reformate un fichier JSON avec une sortie lisible."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description="Reformate un fichier JSON.")
    parser.add_argument("file", type=Path, help="Fichier JSON à reformater")
    parser.add_argument("-i", "--in-place", action="store_true", help="Réécrire le fichier")
    args = parser.parse_args()

    try:
        data = json.loads(args.file.read_text(encoding="utf-8"))
    except FileNotFoundError:
        parser.error(f"fichier introuvable : {args.file}")
    except json.JSONDecodeError as error:
        parser.error(f"JSON invalide à la ligne {error.lineno}, colonne {error.colno}")

    formatted = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    if args.in_place:
        args.file.write_text(formatted, encoding="utf-8")
    else:
        print(formatted, end="")


if __name__ == "__main__":
    main()
