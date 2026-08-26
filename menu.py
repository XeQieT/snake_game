import pygame
from constants import WIDTH, HEIGHT, BLACK, WHITE, BLUE, GREEN, GOLD, RED, GRAY, DIFFICULTIES


class Menu:
    def __init__(self, renderer, highscore_manager=None):
        self.renderer = renderer
        self.highscore_manager = highscore_manager
        self.state = "main"  # main, difficulty, highscores
        self.selected = 0
        self.difficulty_selected = 1  # 0=easy, 1=normal, 2=hard
        self.difficulties = list(DIFFICULTIES.keys())

    def handle_input(self) -> dict:
        """Handle menu input, returns action dictionary"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return {"action": "quit"}
            
            if event.type == pygame.KEYDOWN:
                if self.state == "main":
                    return self._handle_main_menu(event)
                elif self.state == "difficulty":
                    return self._handle_difficulty_menu(event)
                elif self.state == "highscores":
                    return self._handle_highscores_menu(event)
        
        return {"action": None}

    def _handle_main_menu(self, event) -> dict:
        if event.key == pygame.K_UP:
            self.selected = (self.selected - 1) % 3
        elif event.key == pygame.K_DOWN:
            self.selected = (self.selected + 1) % 3
        elif event.key == pygame.K_RETURN:
            if self.selected == 0:  # Play
                self.state = "difficulty"
                return {"action": None}
            elif self.selected == 1:  # High Scores
                self.state = "highscores"
                return {"action": None}
            elif self.selected == 2:  # Quit
                return {"action": "quit"}
        elif event.key == pygame.K_ESCAPE:
            return {"action": "quit"}
        return {"action": None}

    def _handle_difficulty_menu(self, event) -> dict:
        if event.key == pygame.K_UP:
            self.difficulty_selected = (self.difficulty_selected - 1) % 3
        elif event.key == pygame.K_DOWN:
            self.difficulty_selected = (self.difficulty_selected + 1) % 3
        elif event.key == pygame.K_RETURN:
            diff = self.difficulties[self.difficulty_selected]
            return {"action": "start", "difficulty": diff}
        elif event.key == pygame.K_ESCAPE:
            self.state = "main"
        return {"action": None}

    def _handle_highscores_menu(self, event) -> dict:
        if event.key == pygame.K_ESCAPE or event.key == pygame.K_RETURN:
            self.state = "main"
        return {"action": None}

    def draw(self) -> None:
        self.renderer.clear()
        
        if self.state == "main":
            self._draw_main_menu()
        elif self.state == "difficulty":
            self._draw_difficulty_menu()
        elif self.state == "highscores":
            self._draw_highscores()
        
        self.renderer.update()

    def _draw_main_menu(self) -> None:
        if self.renderer.font_title is None or self.renderer.font_medium is None:
            print("\n=== SNAKE GAME ===")
            options = ["Play", "High Scores", "Quit"]
            for i, opt in enumerate(options):
                marker = ">" if i == self.selected else " "
                print(f"{marker} {opt}")
            return
        
        # Title
        title = self.renderer.font_title.render("Snake Game", True, GREEN)
        self.renderer.screen.blit(title, 
                                  (WIDTH//2 - title.get_width()//2, 80))
        
        # Options
        options = ["Play", "High Scores", "Quit"]
        for i, option in enumerate(options):
            color = WHITE if i != self.selected else GREEN
            text = self.renderer.font_medium.render(option, True, color)
            self.renderer.screen.blit(text, 
                                      (WIDTH//2 - text.get_width()//2, 250 + i * 60))
        
        # Controls hint
        hint = self.renderer.font_small.render("Use UP/DOWN, ENTER to select", True, GRAY)
        self.renderer.screen.blit(hint, 
                                  (WIDTH//2 - hint.get_width()//2, HEIGHT - 60))

    def _draw_difficulty_menu(self) -> None:
        if self.renderer.font_title is None or self.renderer.font_medium is None:
            print("\n=== SELECT DIFFICULTY ===")
            diff_names = ["Easy", "Normal", "Hard"]
            for i, name in enumerate(diff_names):
                marker = ">" if i == self.difficulty_selected else " "
                print(f"{marker} {name}")
            return
        
        # Title
        title = self.renderer.font_large.render("Select Difficulty", True, WHITE)
        self.renderer.screen.blit(title, 
                                  (WIDTH//2 - title.get_width()//2, 100))
        
        # Difficulty options
        for i, diff_key in enumerate(self.difficulties):
            diff_info = DIFFICULTIES[diff_key]
            color = diff_info["color"] if i == self.difficulty_selected else GRAY
            text = self.renderer.font_medium.render(diff_info["name"], True, color)
            self.renderer.screen.blit(text, 
                                      (WIDTH//2 - text.get_width()//2, 220 + i * 60))
            
            # Speed indicator
            if i == self.difficulty_selected:
                speed_text = self.renderer.font_small.render(
                    f"Speed: {'Slow' if diff_info['speed'] < 8 else 'Medium' if diff_info['speed'] < 15 else 'Fast'}",
                    True, GRAY)
                self.renderer.screen.blit(speed_text, 
                                          (WIDTH//2 - speed_text.get_width()//2, 255 + i * 60))
                
                # High score for this difficulty
                if self.highscore_manager:
                    highscore = self.highscore_manager.get_highest(diff_key)
                    if highscore > 0:
                        hs_text = self.renderer.font_small.render(
                            f"Best: {highscore}", True, GOLD)
                        self.renderer.screen.blit(hs_text, 
                                                  (WIDTH//2 - hs_text.get_width()//2, 275 + i * 60))
        
        # Controls hint
        hint = self.renderer.font_small.render("UP/DOWN to select, ENTER to start, ESC to go back", True, GRAY)
        self.renderer.screen.blit(hint, 
                                  (WIDTH//2 - hint.get_width()//2, HEIGHT - 60))

    def _draw_highscores(self) -> None:
        if self.renderer.font_large is None or self.renderer.font_small is None:
            print("\n=== HIGH SCORES ===")
            for diff in ["easy", "normal", "hard"]:
                scores = self.highscore_manager.get_highscores(diff) if self.highscore_manager else []
                if scores:
                    print(f"\n{DIFFICULTIES[diff]['name']}:")
                    for i, (score, name) in enumerate(scores[:5]):
                        print(f"  {i+1}. {name}: {score}")
            return
        
        # Title
        title = self.renderer.font_large.render("High Scores", True, GOLD)
        self.renderer.screen.blit(title, 
                                  (WIDTH//2 - title.get_width()//2, 60))
        
        y_offset = 130
        for diff_key in self.difficulties:
            diff_info = DIFFICULTIES[diff_key]
            diff_title = self.renderer.font_medium.render(diff_info["name"], True, diff_info["color"])
            self.renderer.screen.blit(diff_title, 
                                      (WIDTH//2 - 100, y_offset))
            
            scores = self.highscore_manager.get_highscores(diff_key) if self.highscore_manager else []
            y_offset += 35
            
            if scores:
                for i, (score, name) in enumerate(scores[:5]):
                    score_text = self.renderer.font_small.render(
                        f"{i+1}. {name}: {score}", True, WHITE)
                    self.renderer.screen.blit(score_text, 
                                              (WIDTH//2 - 80, y_offset + i * 25))
                y_offset += 140
            else:
                no_scores = self.renderer.font_small.render("No scores yet", True, GRAY)
                self.renderer.screen.blit(no_scores, 
                                          (WIDTH//2 - 80, y_offset))
                y_offset += 60
        
        # Controls hint
        hint = self.renderer.font_small.render("Press ESC or ENTER to go back", True, GRAY)
        self.renderer.screen.blit(hint, 
                                  (WIDTH//2 - hint.get_width()//2, HEIGHT - 40))
