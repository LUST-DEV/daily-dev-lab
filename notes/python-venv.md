# Environnements virtuels Python

Un environnement virtuel isole les dépendances d'un projet et évite qu'une installation modifie les autres projets.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip freeze > requirements.txt
deactivate
```

Le dossier `.venv/` ne doit généralement pas être versionné. Ajoutez-le à `.gitignore` et partagez plutôt un fichier de dépendances reproductible.
