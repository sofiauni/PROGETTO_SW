import importlib.util
import os
import pathlib
import unittest


os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

ROOT = pathlib.Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "import time.py"
SPEC = importlib.util.spec_from_file_location("game_engine", MODULE_PATH)
game_engine = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(game_engine)


class GameEngineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pygame = game_engine.pygame
        cls.pygame.init()

    def setUp(self):
        self.engine = game_engine.GameEngine()

    def tearDown(self):
        self.pygame.quit()

    def test_target_fps_is_60(self):
        self.assertEqual(self.engine.target_fps, 60)

    def test_quit_event_stops_game_loop(self):
        self.pygame.event.post(
            self.pygame.event.Event(self.pygame.QUIT)
        )

        self.engine.start_game_loop()

        self.assertFalse(self.engine.is_running)

    def test_escape_key_stops_game_loop(self):
        self.pygame.event.post(
            self.pygame.event.Event(
                self.pygame.KEYDOWN,
                {"key": self.pygame.K_ESCAPE},
            )
        )

        self.engine.start_game_loop()

        self.assertFalse(self.engine.is_running)


if __name__ == "__main__":
    unittest.main()
