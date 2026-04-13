# Telegram Channel Signature Bot Settings Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Расширить бота так, чтобы у каждого канала были свои настройки режима подписи, текста кнопки, ссылки и текстового шаблона с хранением в SQLite.

**Architecture:** Добавляется тонкий слой SQLite-репозитория, сервис применения подписи и приватные команды управления настройками. Обработчик `channel_post` становится координационным: получает настройки канала и передаёт сообщение в сервис подписи.

**Tech Stack:** Python 3.11+, aiogram 3, python-dotenv, sqlite3, unittest

---

## File Structure
- Modify: `bot/config.py` — путь к БД и текстовый шаблон по умолчанию.
- Create: `bot/db.py` — SQLite schema и CRUD.
- Modify: `bot/keyboards.py` — без крупных изменений.
- Create: `bot/services/__init__.py`
- Create: `bot/services/signatures.py` — применение подписи в режимах `button`/`text`.
- Modify: `bot/handlers/common.py` — обновить `/start`.
- Create: `bot/handlers/private.py` — приватные команды управления настройками.
- Modify: `bot/handlers/channel_posts.py` — получить настройки из БД и применить подпись.
- Modify: `bot/handlers/__init__.py` — подключить новый роутер.
- Modify: `bot/main.py` — инициализация БД и проброс зависимостей.
- Modify: `.env.example`
- Modify: `README.md`
- Create: `tests/test_db.py`
- Create: `tests/test_signatures.py`
- Modify: `tests/test_config.py`
- Modify: `tests/test_handlers.py`
- Modify: `tests/test_main.py`

## Self-Review
- Spec coverage: план покрывает хранение SQLite, режимы `button`/`text`, команды в личке, обновление конфигурации и документации.
- Placeholder scan: плейсхолдеров нет.
- Type consistency: `ChannelSettings`, `Database`, `apply_signature`, `private_router` используются последовательно.
