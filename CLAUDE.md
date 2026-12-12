# CLAUDE.md

Django 6.1 project (early stage, scaffold only). Inherits general guidelines from `c:\Users\tverk\wrksp\CLAUDE.md`.

## Layout

- `crs/` — Django project package (settings, root URLconf, ASGI/WSGI). `ROOT_URLCONF = "crs.urls"`.
- `apps/` — all Django apps live here and are referenced by dotted path (`apps.wits`). `apps/` has an `__init__.py` so `manage.py test` discovers app tests (without it, discovery skips `apps/`).
- `apps/wits/`. `WitsConfig.name = "apps.wits"`. `Wits` model (title, channel, created). Landing page at `/wits/` (modeled on the todo page): list, add and POST-only delete via cotton-ui; URLs are namespaced (`wits:home`, `wits:delete`). Tests: `apps/wits/tests.py`, `apps/todo/tests.py` and `crs/tests.py` (project URLs).
- `apps/todo/` — todo list at `/todo/` (add, toggle done, delete) using cotton-ui; `Todo` model with migration, POST-only toggle/delete views, app-namespaced URLs (`todo:index`, `todo:toggle`, `todo:delete`).
- `templates/cotton/layout.html` — shared Cotton layout (`<c-layout title="...">`) that loads the cotton-ui stylesheet and JS (plus Alpine.js from CDN). `settings.TEMPLATES['DIRS']` points at `templates/`.
- `static/favicon.ico` — site icon (project name: "cant remember stuff"), linked from the shared layout; `settings.STATICFILES_DIRS` points at `static/`.
- `manage.py`, `db.sqlite3` (gitignored, SQLite), `venv/` (gitignored).

URL routing: `crs/urls.py` mounts `admin/`, `wits/` and `todo/` (→ `apps/wits/urls.py`, route `""` named `home`). So the app's page is at `/wits/`; there is no route at `/`.

## Commands

Windows; the venv is at `venv/` (VS Code is configured to use `venv/Scripts/python.exe`).

```
venv\Scripts\activate
pip install -r requirements.txt
python manage.py runserver
python manage.py makemigrations && python manage.py migrate
python manage.py test                 # all tests
python manage.py test apps.wits       # one app
ruff check . ; ruff format .
```

## Conventions

- UI: use django-cotton-ui components (`<c-ui.card>`, `<c-ui.button>`, ...; docs at https://django-cotton.com/ui) in every app. App templates wrap their content in `<c-layout>` and live in `apps/<name>/templates/<name>/`. `django_cotton` must precede `django_cotton_ui` in `INSTALLED_APPS`.
- New apps: create under `apps/` (`python manage.py startapp <name> apps/<name>`), set `name = "apps.<name>"` in its `AppConfig`, add `"apps.<name>"` to `INSTALLED_APPS`, and `include()` its urls in `crs/urls.py`.
- Ruff config in `pyproject.toml`: target py314, line length 88, rules `E F I UP B SIM DJ`, migrations excluded, E501 ignored for `crs/settings.py`. VS Code formats and fixes imports with Ruff on save.
- Dependencies are pinned in `requirements.txt` (Django, django-cotton, django-cotton-ui, ruff, asgiref, sqlparse, tzdata).

## Notes

- `crs/settings.py` is mostly the generated default: `DEBUG = True`, empty `ALLOWED_HOSTS`, the insecure dev `SECRET_KEY` is committed, SQLite DB, UTC timezone. Move secrets to env (`.env` is gitignored) before any deployment.
- `settings.py` ends with a `MAILERS` dict (console email backend). Verify against Django 6.1 docs before relying on it; the classic setting is `EMAIL_BACKEND`.
