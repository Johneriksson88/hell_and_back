# Hell and Back (terminal prototype)

Small terminal RPG prototype with dice roll animation and TinyDB storage.

## Setup
```bash
python -m venv .venv
.\.venv\Scripts\activate  # on Windows
python -m pip install tinydb
```

## Run
```bash
python main.py
```

The TinyDB database stores to `db.json` (ignored by default); remove it from `.gitignore` if you want to commit seed data.
