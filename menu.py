import pygame
from constants import WIDTH, HEIGHT, BLACK, WHITE, BLUE

class Menu:
    def __init__(self, renderer):
        self.renderer = renderer
        self.options = ["Start Game", "Quit"]
        self.selected = 0

    def handle_input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.selected = (self.selected - 1) % len(self.options)
                elif event.key == pygame.K_DOWN:
                    self.selected = (self.selected + 1) % len(self.options)
                elif event.key == pygame.K_RETURN:
                    if self.options[self.selected] == "Start Game":
                        return "start"
                    elif self.options[self.selected] == "Quit":
                        return "quit"
        return None

    def draw(self):
        self.renderer.clear()

        if self.renderer.font_large is None or self.renderer.font_small is None:
            print("\n=== SNAKE GAME ===")
            for i, opt in enumerate(self.options):
                marker = ">" if i == self.selected else " "
                print(f"{marker} {opt}")
            print("Use UP/DOWN arrows and ENTER to select")
            return

        # Normal font-based drawing
        title = self.renderer.font_large.render("Snake Game", True, WHITE)
        self.renderer.screen.blit(title, (WIDTH//2 - title.get_width()//2, HEIGHT//2 - 100))
        for i, option in enumerate(self.options):
            color = WHITE if i != self.selected else BLUE
            text = self.renderer.font_small.render(option, True, color)
            self.renderer.screen.blit(text, (WIDTH//2 - text.get_width()//2, HEIGHT//2 + i * 40))
        self.renderer.update()