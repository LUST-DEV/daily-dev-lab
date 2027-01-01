#!/usr/bin/env python3
"""Affiche les premières lignes d'un fichier CSV de manière lisible."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description="Prévisualise un fichier CSV.")
    parser.add_argument("file", type=Path, help="Fichier CSV à lire")
    parser.add_argument("-n", "--rows", type=int, default=5, help="Nombre de lignes à afficher")
    args = parser.parse_args()

    if args.rows < 1:
        parser.error("rows doit être supérieur à zéro")

    try:
        with args.file.open(newline="", encoding="utf-8") as handle:
            reader = csv.reader(handle)
            for index, row in enumerate(reader):
                if index >= args.rows + 1:
                    break
                print(" | ".join(row))
    except FileNotFoundError:
        parser.error(f"fichier introuvable : {args.file}")


if __name__ == "__main__":
    main()
