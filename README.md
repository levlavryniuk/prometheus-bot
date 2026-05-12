# prometheus-bot

A Telegram bot that returns information about a favourite book.
Built with Python + [python-telegram-bot](https://github.com/python-telegram-bot/python-telegram-bot).

## Commands

| Command  | Description            |
|----------|------------------------|
| `/start` | Welcome message        |
| `/book`  | Favourite book details |
| `/help`  | List all commands      |

---

## Getting a Telegram token

1. Open Telegram and search for **@BotFather**
2. Send `/newbot` and follow the prompts
3. Copy the token you receive (looks like `123456789:ABCdef...`)

---

## Running locally (Python)

```bash
pip install -r requirements.txt
TELEGRAM_TOKEN=your_token_here python3 bot.py
```

## Running locally (Docker)

```bash
docker pull ghcr.io/<your-github-username>/<repo-name>:latest
docker run --rm -e TELEGRAM_TOKEN=your_token_here \
  ghcr.io/<your-github-username>/<repo-name>:latest
```

---

## CI/CD pipeline

The GitHub Actions workflow runs on every push to `main`:

```
lint  →  test  →  build & push to GHCR
```

No secrets need to be added — the workflow uses the built-in `GITHUB_TOKEN`.

---

## Running tests locally

```bash
pip install -r requirements.txt
pytest tests/ -v
```
