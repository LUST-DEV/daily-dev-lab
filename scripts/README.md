# Scripts

## `text_stats.py`

Affiche le nombre de lignes, mots et caractères d'un fichier texte, ainsi qu'une estimation du temps de lecture.

```bash
python3 scripts/text_stats.py notes/README.md
python3 scripts/text_stats.py notes/README.md --json
python3 scripts/text_stats.py notes/README.md --words-per-minute 250
```

## `slugify.py`

Transforme un titre en slug minuscule, pratique pour une URL ou un nom de fichier.

```bash
python3 scripts/slugify.py "Café crème : édition #1 !"
# cafe-creme-edition-1
```

## `json_pretty.py`

Valide et reformate un fichier JSON avec une indentation de deux espaces. Par défaut, le résultat est affiché dans le terminal ; `--in-place` réécrit le fichier.

```bash
python3 scripts/json_pretty.py data.json
python3 scripts/json_pretty.py data.json --in-place
```

## Tests

Depuis le dossier `scripts/` :

```bash
python3 -m unittest test_text_stats.py test_slugify.py test_json_pretty.py
```

## `env_report.py`

Affiche les informations principales de l'environnement Python et du système, pratique pour diagnostiquer un script.

```bash
python3 scripts/env_report.py
python3 scripts/env_report.py --one-line
```

## `csv_preview.py`

Affiche l'en-tête et les premières lignes d'un fichier CSV sans dépendance externe.

```bash
python3 scripts/csv_preview.py data.csv --rows 10
```
