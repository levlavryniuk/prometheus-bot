import pytest
from unittest.mock import AsyncMock, MagicMock

from bot import start, help_command, book_command, get_book_text, BOOK


def make_update() -> MagicMock:
    update = MagicMock()
    update.message.reply_text = AsyncMock()
    return update


# ── Data integrity ────────────────────────────────────────────────────────────

def test_book_has_all_required_fields():
    for field in ("title", "author", "year", "genre", "description", "rating", "isbn"):
        assert field in BOOK, f"Missing field: {field}"
        assert BOOK[field], f"Field '{field}' is empty"


def test_book_year_is_int():
    assert isinstance(BOOK["year"], int)


# ── Text formatting ───────────────────────────────────────────────────────────

def test_get_book_text_contains_title():
    assert BOOK["title"] in get_book_text()


def test_get_book_text_contains_author():
    assert BOOK["author"] in get_book_text()


def test_get_book_text_contains_isbn():
    assert BOOK["isbn"] in get_book_text()


def test_get_book_text_is_nonempty():
    assert len(get_book_text()) > 0


# ── Handlers ──────────────────────────────────────────────────────────────────

@pytest.mark.asyncio
async def test_start_sends_reply():
    update = make_update()
    await start(update, MagicMock())
    update.message.reply_text.assert_called_once()


@pytest.mark.asyncio
async def test_start_mentions_book_command():
    update = make_update()
    await start(update, MagicMock())
    text = update.message.reply_text.call_args[0][0]
    assert "/book" in text


@pytest.mark.asyncio
async def test_help_sends_reply():
    update = make_update()
    await help_command(update, MagicMock())
    update.message.reply_text.assert_called_once()


@pytest.mark.asyncio
async def test_book_command_sends_reply():
    update = make_update()
    await book_command(update, MagicMock())
    update.message.reply_text.assert_called_once()


@pytest.mark.asyncio
async def test_book_command_uses_markdown():
    update = make_update()
    await book_command(update, MagicMock())
    kwargs = update.message.reply_text.call_args[1]
    assert kwargs.get("parse_mode") == "Markdown"


@pytest.mark.asyncio
async def test_book_command_text_contains_title():
    update = make_update()
    await book_command(update, MagicMock())
    text = update.message.reply_text.call_args[0][0]
    assert BOOK["title"] in text
