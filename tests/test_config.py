import os
import unittest
from unittest.mock import patch


class ConfigTests(unittest.TestCase):
    def test_load_config_requires_token(self) -> None:
        from bot.config import load_config

        with patch("bot.config.load_dotenv"), patch.dict(os.environ, {}, clear=True):
            with self.assertRaisesRegex(RuntimeError, "BOT_TOKEN"):
                load_config()

    def test_load_config_reads_database_and_template_defaults(self) -> None:
        from bot.config import load_config

        with patch("bot.config.load_dotenv"), patch.dict(os.environ, {"BOT_TOKEN": "123:abc"}, clear=True):
            config = load_config()

        self.assertEqual(config.database_path, "data/bot.sqlite3")
        self.assertEqual(config.text_template, "YDev / Подписаться: {url}")


if __name__ == "__main__":
    unittest.main()
