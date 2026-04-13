import tempfile
import unittest
from pathlib import Path


class DatabaseTests(unittest.TestCase):
    def test_get_or_create_channel_settings_persists_defaults(self) -> None:
        from bot.config import Config
        from bot.db import Database

        with tempfile.TemporaryDirectory() as tmp_dir:
            db_path = Path(tmp_dir) / "bot.sqlite3"
            database = Database(str(db_path))
            config = Config(
                bot_token="123:abc",
                button_text="Button",
                subscribe_url="https://example.com",
                text_template="Follow: {url}",
            )

            database.initialize()
            settings = database.get_or_create_channel_settings(1001, "Test Channel", config)

            self.assertEqual(settings.channel_id, 1001)
            self.assertEqual(settings.channel_title, "Test Channel")
            self.assertEqual(settings.signature_mode, "button")
            self.assertEqual(settings.button_text, "Button")
            self.assertEqual(settings.subscribe_url, "https://example.com")
            self.assertEqual(settings.text_template, "Follow: {url}")

    def test_update_channel_settings_changes_mode_and_text(self) -> None:
        from bot.config import Config
        from bot.db import Database

        with tempfile.TemporaryDirectory() as tmp_dir:
            db_path = Path(tmp_dir) / "bot.sqlite3"
            database = Database(str(db_path))
            config = Config(bot_token="123:abc")

            database.initialize()
            database.get_or_create_channel_settings(1001, "Test Channel", config)
            updated = database.update_channel_settings(
                1001,
                signature_mode="text",
                button_text="Join",
                subscribe_url="https://t.me/custom",
                text_template="Join us: {url}",
            )

            self.assertEqual(updated.signature_mode, "text")
            self.assertEqual(updated.button_text, "Join")
            self.assertEqual(updated.subscribe_url, "https://t.me/custom")
            self.assertEqual(updated.text_template, "Join us: {url}")


if __name__ == "__main__":
    unittest.main()
