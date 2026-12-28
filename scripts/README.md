# Scripts

## `text_stats.py`

Affiche le nombre de lignes, mots et caractères d'un fichier texte, ainsi qu'une estimation du temps de lecture.

```bash
python3 scripts/text_stats.py notes/README.md
python3 scripts/text_stats.py notes/README.md --json
python3 scripts/text_stats.py notes/README.md --words-per-minute 250
```

Les tests se lancent depuis le dossier `scripts/` :

```bash
python3 -m unittest test_text_stats.py
```
