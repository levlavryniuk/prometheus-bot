FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir python-telegram-bot==21.3

COPY bot.py .

CMD ["python", "bot.py"]
