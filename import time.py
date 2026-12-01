import pygame


class GameEngine:
    TARGET_FPS = 60
    MAX_DELTA_TIME = 0.1
    SCREEN_WIDTH = 1280
    SCREEN_HEIGHT = 720

    def __init__(self):
        self.is_running = False
        self.target_fps = self.TARGET_FPS

        pygame.init()
        self.screen_width = self.SCREEN_WIDTH
        self.screen_height = self.SCREEN_HEIGHT
        self.screen = pygame.display.set_mode(
            (self.screen_width, self.screen_height)
        )
        pygame.display.set_caption("WASP-76b - FPS Game")

        self.font = pygame.font.Font(None, 36)
        self.clock = pygame.time.Clock()

    def start_game_loop(self):
        """Run update/render at the configured frame rate until stopped."""
        self.is_running = True

        while self.is_running:
            dt = self.clock.tick(self.target_fps) / 1000.0
            dt = min(dt, self.MAX_DELTA_TIME)

            self.handle_events()
            if not self.is_running:
                break

            self.update_state(dt)
            self.render_frame()

        pygame.quit()

    def handle_events(self):
        """Capture window and keyboard events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.is_running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                self.is_running = False

    def update_state(self, dt: float):
        """Update game state. Delta time is seconds since the previous frame."""
        pass

    def render_frame(self):
        """Draw the game screen and HUD."""
        self.screen.fill((30, 30, 40))

        start_text = self.font.render(
            "START GAME", True, (255, 255, 255)
        )
        text_x = self.screen_width // 2 - start_text.get_width() // 2
        text_y = self.screen_height // 2 - start_text.get_height() // 2
        self.screen.blit(start_text, (text_x, text_y))

        pygame.display.flip()


if __name__ == "__main__":
    engine = GameEngine()
    engine.start_game_loop()
