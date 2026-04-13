import asyncio
import unittest
from types import SimpleNamespace
from unittest.mock import AsyncMock


class SignatureTests(unittest.TestCase):
    def test_apply_button_signature_uses_reply_markup_edit(self) -> None:
        from bot.db import ChannelSettings
        from bot.services.signatures import apply_signature

        bot = SimpleNamespace(
            edit_message_reply_markup=AsyncMock(),
            edit_message_text=AsyncMock(),
            edit_message_caption=AsyncMock(),
        )
        message = SimpleNamespace(
            chat=SimpleNamespace(id=-1001),
            message_id=10,
            text="Hello",
            caption=None,
            reply_markup=None,
            entities=None,
            caption_entities=None,
        )
        settings = ChannelSettings(
            channel_id=-1001,
            channel_title="Test",
            signature_mode="button",
            button_text="Join",
            subscribe_url="https://t.me/custom",
            text_template="Join: {url}",
            updated_at="2026-04-13T00:00:00",
        )

        result = asyncio.run(apply_signature(bot, message, settings))

        self.assertTrue(result)
        bot.edit_message_reply_markup.assert_awaited_once()
        bot.edit_message_text.assert_not_called()
        bot.edit_message_caption.assert_not_called()

    def test_apply_text_signature_appends_line_to_text(self) -> None:
        from bot.db import ChannelSettings
        from bot.services.signatures import apply_signature

        bot = SimpleNamespace(
            edit_message_reply_markup=AsyncMock(),
            edit_message_text=AsyncMock(),
            edit_message_caption=AsyncMock(),
        )
        message = SimpleNamespace(
            chat=SimpleNamespace(id=-1001),
            message_id=11,
            text="Hello",
            caption=None,
            reply_markup=None,
            entities=None,
            caption_entities=None,
        )
        settings = ChannelSettings(
            channel_id=-1001,
            channel_title="Test",
            signature_mode="text",
            button_text="Join",
            subscribe_url="https://t.me/custom",
            text_template="Join: {url}",
            updated_at="2026-04-13T00:00:00",
        )

        result = asyncio.run(apply_signature(bot, message, settings))

        self.assertTrue(result)
        bot.edit_message_text.assert_awaited_once()
        kwargs = bot.edit_message_text.await_args.kwargs
        self.assertEqual(kwargs["text"], "Hello\n\nJoin: https://t.me/custom")

    def test_apply_text_signature_skips_duplicate_text(self) -> None:
        from bot.db import ChannelSettings
        from bot.services.signatures import apply_signature

        bot = SimpleNamespace(
            edit_message_reply_markup=AsyncMock(),
            edit_message_text=AsyncMock(),
            edit_message_caption=AsyncMock(),
        )
        message = SimpleNamespace(
            chat=SimpleNamespace(id=-1001),
            message_id=11,
            text="Hello\n\nJoin: https://t.me/custom",
            caption=None,
            reply_markup=None,
            entities=None,
            caption_entities=None,
        )
        settings = ChannelSettings(
            channel_id=-1001,
            channel_title="Test",
            signature_mode="text",
            button_text="Join",
            subscribe_url="https://t.me/custom",
            text_template="Join: {url}",
            updated_at="2026-04-13T00:00:00",
        )

        result = asyncio.run(apply_signature(bot, message, settings))

        self.assertFalse(result)
        bot.edit_message_text.assert_not_called()


if __name__ == "__main__":
    unittest.main()
