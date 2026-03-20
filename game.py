import pygame
from models import Snake, Food
from input_handler import InputHandler
from renderer import Renderer
from constants import SPEED

class Game:
    def __init__(self):
        self.renderer = Renderer()
        self.input_handler = InputHandler()
        self.clock = pygame.time.Clock()
        self.reset()

    def reset(self) -> None:
        start_x = 300  # WIDTH//2
        start_y = 200  # HEIGHT//2
        self.snake = Snake([start_x, start_y])
        self.food = Food()
        self.score = 0
        self.running = True

    def process_events(self) -> None:
        direction = self.input_handler.get_direction()
        if direction:
            self.snake.change_direction(direction)

        # Quit check
        if self.input_handler.get_quit():
            pygame.quit()
            raise SystemExit

    def update(self) -> None:
        self.snake.move()

        # Eat food?
        if self.snake.head() == self.food.position():
            self.score += 1
            self.food.respawn(self.snake.body)
        else:
            self.snake.shrink()

        # Collisions
        if self.snake.collides_with_self() or self.snake.collides_with_wall():
            self.running = False

    def draw(self) -> None:
        self.renderer.clear()
        self.snake.draw(self.renderer.screen)
        self.food.draw(self.renderer.screen)
        self.renderer.draw_score(self.score)
        self.renderer.update()

    def run(self) -> None:
        while True:
            if self.running:
                self.process_events()
                self.update()
                self.draw()
                self.clock.tick(SPEED)
            else:
                self.renderer.draw_game_over(self.score)
                action = self.input_handler.wait_for_restart_or_quit()
                if action == "restart":
                    self.reset()
                else:
                    pygame.quit()
                    return