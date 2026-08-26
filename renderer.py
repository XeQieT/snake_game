import pygame
from constants import WIDTH, HEIGHT, BLACK, WHITE, BLUE, GRAY, CELL_SIZE, GRID_COLOR, DIFFICULTIES, GOLD, GREEN


class Renderer:
    def __init__(self):
        if not pygame.get_init():
            pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Snake Game")
        self.clock = pygame.time.Clock()

        self.font_small = None
        self.font_medium = None
        self.font_large = None
        self.font_title = None
        self._init_fonts()

    def _init_fonts(self):
        try:
            if not pygame.font.get_init():
                pygame.font.init()
            self.font_small = pygame.font.SysFont("Arial", 18)
            self.font_medium = pygame.font.SysFont("Arial", 24)
            self.font_large = pygame.font.SysFont("Arial", 36)
            self.font_title = pygame.font.SysFont("Arial", 48)
        except (ImportError, NotImplementedError, AttributeError, pygame.error, ModuleNotFoundError):
            try:
                self.font_small = pygame.font.Font(None, 20)
                self.font_medium = pygame.font.Font(None, 28)
                self.font_large = pygame.font.Font(None, 40)
                self.font_title = pygame.font.Font(None, 56)
            except Exception:
                print("Warning: Font rendering is not available.")
                self.font_small = None
                self.font_medium = None
                self.font_large = None
                self.font_title = None

    def clear(self) -> None:
        self.screen.fill(BLACK)
        self._draw_grid()

    def _draw_grid(self) -> None:
        """Draw background grid"""
        for x in range(0, WIDTH, CELL_SIZE):
            pygame.draw.line(self.screen, GRID_COLOR, (x, 0), (x, HEIGHT))
        for y in range(0, HEIGHT, CELL_SIZE):
            pygame.draw.line(self.screen, GRID_COLOR, (0, y), (WIDTH, y))

    def draw_score(self, score: int, difficulty: str, highscore: int,
                   sound_enabled: bool = True, bonus_remaining: float = 0.0) -> None:
        if self.font_small is None:
            return
        
        diff_info = DIFFICULTIES.get(difficulty, DIFFICULTIES["normal"])
        diff_name = diff_info["name"]
        diff_color = diff_info["color"]
        
        # Score
        score_text = self.font_small.render(f"Score: {score}", True, WHITE)
        self.screen.blit(score_text, (10, 10))
        
        # Difficulty
        diff_text = self.font_small.render(f"{diff_name}", True, diff_color)
        self.screen.blit(diff_text, (WIDTH - diff_text.get_width() - 10, 10))
        
        # High score
        if highscore > 0:
            high_text = self.font_small.render(f"Best: {highscore}", True, GRAY)
            self.screen.blit(high_text, (10, 30))

        # Sound indicator
        sound_label = "Sound: ON" if sound_enabled else "Sound: OFF"
        sound_color = GREEN if sound_enabled else GRAY
        sound_text = self.font_small.render(sound_label, True, sound_color)
        self.screen.blit(sound_text, (WIDTH - sound_text.get_width() - 10, 30))

        # Bonus food timer bar
        if bonus_remaining > 0:
            bar_w = 60
            bar_h = 6
            bar_x = WIDTH // 2 - bar_w // 2
            bar_y = 12
            pygame.draw.rect(self.screen, GRAY, (bar_x, bar_y, bar_w, bar_h), border_radius=2)
            fill_w = int(bar_w * bonus_remaining)
            if fill_w > 0:
                color = GOLD if bonus_remaining > 0.3 else (255, 100, 50)
                pygame.draw.rect(self.screen, color, (bar_x, bar_y, fill_w, bar_h), border_radius=2)
            bonus_label = self.font_small.render("BONUS", True, GOLD)
            self.screen.blit(bonus_label, (bar_x + bar_w // 2 - bonus_label.get_width() // 2, bar_y + 10))

    def draw_countdown(self, number: int) -> None:
        if self.font_title is None:
            return
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 120))
        self.screen.blit(overlay, (0, 0))
        text = self.font_title.render(str(number), True, WHITE)
        self.screen.blit(text, (WIDTH // 2 - text.get_width() // 2, HEIGHT // 2 - text.get_height() // 2))

    def draw_pause(self) -> None:
        if self.font_large is None:
            return
        
        # Semi-transparent overlay
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        self.screen.blit(overlay, (0, 0))
        
        pause_text = self.font_large.render("PAUSED", True, WHITE)
        hint_text = self.font_small.render("P — resume", True, GRAY)
        menu_text = self.font_small.render("ESC — menu", True, GRAY)
        sound_text = self.font_small.render("M — toggle sound", True, GRAY)
        
        self.screen.blit(pause_text,
                        (WIDTH//2 - pause_text.get_width()//2, HEIGHT//2 - 50))
        self.screen.blit(hint_text,
                        (WIDTH//2 - hint_text.get_width()//2, HEIGHT//2 + 5))
        self.screen.blit(menu_text,
                        (WIDTH//2 - menu_text.get_width()//2, HEIGHT//2 + 30))
        self.screen.blit(sound_text,
                        (WIDTH//2 - sound_text.get_width()//2, HEIGHT//2 + 55))

    def draw_game_over(self, score: int, difficulty: str, highscore_manager) -> None:
        self.screen.fill(BLACK)
        self._draw_grid()
        
        if self.font_large is None or self.font_small is None:
            print(f"GAME OVER. Your score: {score}. Press ENTER to restart or Q to quit.")
            return
        
        # Title
        game_over = self.font_large.render("GAME OVER", True, (255, 50, 50))
        self.screen.blit(game_over,
                        (WIDTH//2 - game_over.get_width()//2, HEIGHT//2 - 100))
        
        # Score
        score_text = self.font_medium.render(f"Your Score: {score}", True, WHITE)
        self.screen.blit(score_text,
                        (WIDTH//2 - score_text.get_width()//2, HEIGHT//2 - 40))
        
        # Check if it's a high score
        if highscore_manager and highscore_manager.is_highscore(difficulty, score):
            new_record = self.font_medium.render("NEW HIGH SCORE!", True, (255, 215, 0))
            self.screen.blit(new_record,
                           (WIDTH//2 - new_record.get_width()//2, HEIGHT//2))
        
        # Show top scores
        top_scores = highscore_manager.get_highscores(difficulty) if highscore_manager else []
        if top_scores:
            scores_title = self.font_small.render("Top Scores:", True, GRAY)
            self.screen.blit(scores_title, (WIDTH//2 - 50, HEIGHT//2 + 50))
            for i, (s, name) in enumerate(top_scores[:5]):
                score_str = self.font_small.render(f"{i+1}. {name}: {s}", True, GRAY)
                self.screen.blit(score_str, (WIDTH//2 - 50, HEIGHT//2 + 75 + i * 22))
        
        # Instructions
        restart_text = self.font_small.render("Press ENTER to restart, ESC for menu", True, GRAY)
        self.screen.blit(restart_text,
                        (WIDTH//2 - restart_text.get_width()//2, HEIGHT - 50))
        pygame.display.flip()

    def update(self) -> None:
        pygame.display.flip()
