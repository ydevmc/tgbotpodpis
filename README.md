# Telegram Bot For Channel Signature

Бот на `aiogram 3`, который пытается автоматически подписывать новые посты канала и хранит настройки отдельно для каждого канала.

## Возможности
- Обрабатывает новые события `channel_post`.
- Поддерживает два режима подписи:
  - `button` — inline-кнопка.
  - `text` — строка в конце текста или caption.
- Хранит настройки каналов в SQLite.
- Позволяет менять режим, текст кнопки, ссылку и текстовую подпись через команды в личке.

## Ограничения
- Бот работает только с новыми постами после запуска.
- Telegram Bot API не гарантирует получение всех событий о ручных публикациях в канале.
- Если апдейт `channel_post` не пришёл, сообщение не будет обработано.
- В режиме `button` бот заменяет существующую клавиатуру сообщения своей кнопкой.
- В режиме `text` бот редактирует `text` или `caption`; для медиа без caption текстовая подпись не применяется.

## Команды в личке
- `/channels`
- `/show_settings <channel_id>`
- `/set_mode <channel_id> <button|text>`
- `/set_button_text <channel_id> <text>`
- `/set_url <channel_id> <url>`
- `/set_text_template <channel_id> <template>`

Шаблон для `/set_text_template` должен содержать `{url}`.

## Запуск
### Bash/Zsh
1. `python -m venv .venv`
2. `source .venv/bin/activate`
3. `python -m pip install -r requirements.txt`
4. `cp .env.example .env`
5. `python -m bot.main`

### Fish
1. `python -m venv .venv`
2. `source .venv/bin/activate.fish`
3. `python -m pip install -r requirements.txt`
4. `cp .env.example .env`
5. `python -m bot.main`

## Конфигурация
- `BOT_TOKEN`
- `BUTTON_TEXT`
- `SUBSCRIBE_URL`
- `TEXT_TEMPLATE`
- `DATABASE_PATH`
- `LOG_LEVEL`

## Требования к боту
- Бот должен быть администратором канала.
- У бота должно быть право на редактирование сообщений.
