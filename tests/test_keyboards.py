import unittest


class KeyboardTests(unittest.TestCase):
    def test_build_subscribe_keyboard_contains_single_url_button(self) -> None:
        from bot.keyboards import build_subscribe_keyboard

        markup = build_subscribe_keyboard("YDev / Подписаться", "https://t.me/ydevstudio")

        self.assertEqual(len(markup.inline_keyboard), 1)
        self.assertEqual(len(markup.inline_keyboard[0]), 1)
        button = markup.inline_keyboard[0][0]
        self.assertEqual(button.text, "YDev / Подписаться")
        self.assertEqual(button.url, "https://t.me/ydevstudio")


if __name__ == "__main__":
    unittest.main()
