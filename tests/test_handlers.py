import unittest


class HandlerTests(unittest.TestCase):
    def test_common_router_has_name(self) -> None:
        from bot.handlers.common import router

        self.assertEqual(router.name, "common")

    def test_start_text_is_safe_for_html_parse_mode(self) -> None:
        from bot.handlers.common import START_TEXT

        self.assertNotIn("<", START_TEXT)
        self.assertNotIn(">", START_TEXT)

    def test_channel_posts_router_has_name(self) -> None:
        from bot.handlers.channel_posts import router

        self.assertEqual(router.name, "channel_posts")

    def test_private_router_has_name(self) -> None:
        from bot.handlers.private import router

        self.assertEqual(router.name, "private")

    def test_parse_channel_command_requires_channel_id_and_value(self) -> None:
        from bot.handlers.private import parse_channel_command_args

        channel_id, value = parse_channel_command_args("1001 text")
        self.assertEqual(channel_id, 1001)
        self.assertEqual(value, "text")

        with self.assertRaisesRegex(ValueError, "channel_id"):
            parse_channel_command_args("text")


if __name__ == "__main__":
    unittest.main()
