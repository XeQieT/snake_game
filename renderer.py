import pygame
from constants import WIDTH, HEIGHT, BLACK, WHITE

class Renderer:
    def __init__(self):
        if not pygame.get_init():
            pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Snake Game")

        self.font_small = None
        self.font_large = None
        self._init_fonts()

    def _init_fonts(self):
        try:
            if not pygame.font.get_init():
                pygame.font.init()
            self.font_small = pygame.font.SysFont("Arial", 20)
            self.font_large = pygame.font.SysFont("Arial", 40)
        except (ImportError, NotImplementedError, AttributeError, pygame.error) as e:
            try:
                self.font_small = pygame.font.Font(None, 20)
                self.font_large = pygame.font.Font(None, 40)
            except (ImportError, NotImplementedError, AttributeError, pygame.error):
                print("Warning: Font rendering is not available. Score will not be displayed.")
                self.font_small = None
                self.font_large = None

    def clear(self) -> None:
        self.screen.fill(BLACK)

    def draw_score(self, score: int) -> None:
        if self.font_small is None:
            return
        text = self.font_small.render(f"Score: {score}", True, WHITE)
        self.screen.blit(text, (10, 10))

    def draw_game_over(self, score: int) -> None:
        self.screen.fill(BLACK)
        if self.font_large is None or self.font_small is None:
            print(f"GAME OVER. Your score: {score}. Press R to restart or Q to quit.")
            return
        game_over = self.font_large.render("GAME OVER", True, WHITE)
        score_text = self.font_small.render(f"Your score: {score}", True, WHITE)
        restart_text = self.font_small.render("Press R to restart or Q to quit", True, WHITE)

        self.screen.blit(game_over,
                         (WIDTH//2 - game_over.get_width()//2, HEIGHT//2 - 60))
        self.screen.blit(score_text,
                         (WIDTH//2 - score_text.get_width()//2, HEIGHT//2))
        self.screen.blit(restart_text,
                         (WIDTH//2 - restart_text.get_width()//2, HEIGHT//2 + 40))
        pygame.display.flip()

    def update(self) -> None:
        pygame.display.flip()