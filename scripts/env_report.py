#!/usr/bin/env python3
"""Affiche les informations utiles sur l'environnement Python courant."""

from __future__ import annotations

import argparse
import platform
import sys


def build_report() -> dict[str, str]:
    return {
        "python": platform.python_version(),
        "implementation": platform.python_implementation(),
        "system": platform.system(),
        "release": platform.release(),
        "architecture": platform.machine(),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Affiche un résumé de l'environnement Python.")
    parser.add_argument("--one-line", action="store_true", help="Afficher une ligne compacte")
    args = parser.parse_args()

    report = build_report()
    if args.one_line:
        print(" | ".join(f"{key}={value}" for key, value in report.items()))
        return

    for key, value in report.items():
        print(f"{key.capitalize():14}: {value}")
    print(f"Executable      : {sys.executable}")


if __name__ == "__main__":
    main()
