import pygame
from models import Snake, Food
from input_handler import InputHandler
from renderer import Renderer
from constants import SPEED, WIDTH, HEIGHT
from menu import Menu

class Game:
    def __init__(self):
        self.renderer = Renderer()
        self.input_handler = InputHandler()
        self.clock = pygame.time.Clock()
        self.menu = Menu(self.renderer)
        self.mode = "menu"
        self.score = 0
        self.running = False

    def reset_game(self):
        start_x = WIDTH // 2
        start_y = HEIGHT // 2
        self.snake = Snake([start_x, start_y])
        self.food = Food()
        self.score = 0
        self.running = True

    def handle_menu(self):
        action = self.menu.handle_input()
        if action == "start":
            self.reset_game()
            self.mode = "game"
        elif action == "quit":
            pygame.quit()
            raise SystemExit

        self.menu.draw()
        self.clock.tick(30)

    def handle_game(self):
        direction = self.input_handler.get_direction()
        if direction:
            self.snake.change_direction(direction)

        if self.input_handler.get_quit():
            pygame.quit()
            raise SystemExit

        self.snake.move()
        if self.snake.head() == self.food.position():
            self.score += 1
            self.food.respawn(self.snake.body)
        else:
            self.snake.shrink()

        if self.snake.collides_with_self() or self.snake.collides_with_wall():
            self.running = False

        self.renderer.clear()
        self.snake.draw(self.renderer.screen)
        self.food.draw(self.renderer.screen)
        self.renderer.draw_score(self.score)
        self.renderer.update()

        self.clock.tick(SPEED)

        if not self.running:
            self.renderer.draw_game_over(self.score)
            self.input_handler.wait_for_any_key()
            self.mode = "menu"

    def run(self):
        while True:
            if self.mode == "menu":
                self.handle_menu()
            elif self.mode == "game":
                self.handle_game()