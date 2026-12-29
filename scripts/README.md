# Scripts

## `text_stats.py`

Affiche le nombre de lignes, mots et caractères d'un fichier texte, ainsi qu'une estimation du temps de lecture.

```bash
python3 scripts/text_stats.py notes/README.md
python3 scripts/text_stats.py notes/README.md --json
python3 scripts/text_stats.py notes/README.md --words-per-minute 250
```

## `slugify.py`

Transforme un titre en slug minuscule, pratique pour une URL ou un nom de fichier. Les accents et la ponctuation sont retirés.

```bash
python3 scripts/slugify.py "Café crème : édition #1 !"
# cafe-creme-edition-1

python3 scripts/slugify.py "Notes du jour" --separator _
# notes_du_jour
```

## Tests

Depuis le dossier `scripts/` :

```bash
python3 -m unittest test_text_stats.py test_slugify.py
```
