import unittest


class MainTests(unittest.TestCase):
    def test_create_dispatcher_returns_dispatcher_instance(self) -> None:
        from bot.main import create_dispatcher

        dispatcher = create_dispatcher()
        self.assertEqual(type(dispatcher).__name__, "Dispatcher")

    def test_create_dispatcher_includes_private_router(self) -> None:
        from bot.main import create_dispatcher

        dispatcher = create_dispatcher()
        names = [router.name for router in dispatcher.sub_routers]
        self.assertIn("private", names)


if __name__ == "__main__":
    unittest.main()
