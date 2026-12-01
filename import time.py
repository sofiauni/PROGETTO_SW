import time
import pygame

class GameEngine:
    def __init__(self):
        self.is_running = False
        self.target_fps = 60
        self.target_frame_time = 1.0 / self.target_fps
        
        # Inizializzazione di Pygame e creazione della finestra di gioco
        pygame.init()
        self.screen_width = 1280
        self.screen_height = 720
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("WASP-76b - FPS Game")
        
        # Font per l'HUD (interfaccia)
        self.font = pygame.font.Font(None, 36)

    def start_game_loop(self):
        self.is_running = True
        last_time = time.time()

        while self.is_running:
            current_time = time.time()
            dt = current_time - last_time
            last_time = current_time

            # 1. Gestione eventi (es. chiusura finestra o tasti premuti)
            self.handle_events()

            # 2. Aggiornamento dello stato
            self.update_state(dt)

            # 3. Rendering della schermata
            self.render_frame()

            # Sincronizzazione a 60 FPS
            elapsed_time = time.time() - current_time
            if elapsed_time < self.target_frame_time:
                time.sleep(self.target_frame_time - elapsed_time)

        pygame.quit()

    def handle_events(self):
        """Cattura la chiusura della finestra o gli input di base."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.is_running = False

    def update_state(self, dt: float):
        """Aggiorna la logica di gioco (posizione Kyro, nemici, ambiente)."""
        pass

    def render_frame(self):
        """Disegna la schermata di gioco (GameView / HUD)."""
        # Pulisce lo schermo (es. sfondo nero o grigio scuro per l'atmosfera ostile)
        self.screen.fill((30, 30, 40))

        # Simula renderWorld (disegno del mondo di gioco con luminosità)
        # (Qui disegneresti la mappa, Kyro, i nemici e gli oggetti)
        
        # Simula renderHUD (mostra HP e temperatura in alto a schermo)[cite: 1]
        start_text = self.font.render("START GAME", True, (255, 255, 255))
        
        self.screen.blit(start_text, (self.screen_width // 2 - start_text.get_width() // 2, self.screen_height // 2 - start_text.get_height() // 2))

        # Aggiorna effettivamente il display del monitor
        pygame.display.flip()

# Avvio del gioco
if __name__ == "__main__":
    engine = GameEngine()
    engine.start_game_loop()