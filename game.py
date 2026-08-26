import random
import pygame
from models import Snake, Food, BonusFood, ParticleSystem
from input_handler import InputHandler
from renderer import Renderer
from constants import (
    DIFFICULTIES, BONUS_CHANCE, BONUS_SCORE,
    SPEED_BONUS_INTERVAL, MAX_SPEED_BONUS, COUNTDOWN_SECONDS,
)
from menu import Menu
from highscore import HighScoreManager
from sound_manager import SoundManager


class Game:
    def __init__(self):
        self.renderer = Renderer()
        self.input_handler = InputHandler()
        self.clock = pygame.time.Clock()
        
        # Managers
        self.highscore_manager = HighScoreManager()
        self.sound_manager = SoundManager()
        
        # Menu
        self.menu = Menu(self.renderer, self.highscore_manager)
        
        # Game state
        self.mode = "menu"  # menu, countdown, game, paused, gameover
        self.difficulty = "normal"
        self.score = 0
        self.running = False
        self.countdown_value = 0
        self.countdown_start = 0
        
        # Particles
        self.particles = ParticleSystem()

    def reset_game(self, difficulty: str = "normal"):
        start_x = (self.renderer.screen.get_width() // 40) * 20
        start_y = (self.renderer.screen.get_height() // 40) * 20
        self.snake = Snake([start_x, start_y])
        self.food = Food()
        self.food.respawn(self.snake.body)
        self.bonus_food = BonusFood()
        self.particles = ParticleSystem()
        self.score = 0
        self.difficulty = difficulty
        self.running = True
        
        self.sound_manager.play('start')

    def _start_countdown(self, difficulty: str):
        self.reset_game(difficulty)
        self.countdown_value = COUNTDOWN_SECONDS
        self.countdown_start = pygame.time.get_ticks()
        self.mode = "countdown"

    def _get_game_speed(self) -> int:
        base = DIFFICULTIES[self.difficulty]["speed"]
        bonus = min(self.score // SPEED_BONUS_INTERVAL, MAX_SPEED_BONUS)
        return base + bonus

    def _occupied_positions(self) -> list:
        positions = [seg[:] for seg in self.snake.body]
        if self.bonus_food.is_active():
            positions.append(self.bonus_food.position())
        return positions

    def handle_menu(self) -> bool:
        """Handle menu state. Returns True if should continue, False to quit."""
        result = self.menu.handle_input()
        
        if result.get("action") == "quit":
            return False
        
        if result.get("action") == "start":
            difficulty = result.get("difficulty", "normal")
            self._start_countdown(difficulty)
        
        self.menu.draw()
        self.clock.tick(30)
        return True

    def handle_countdown(self) -> bool:
        """Show 3-2-1 countdown before gameplay starts."""
        elapsed = pygame.time.get_ticks() - self.countdown_start
        remaining = COUNTDOWN_SECONDS - elapsed // 1000

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

        self.renderer.clear()
        self.snake.draw(self.renderer.screen)
        self.food.draw(self.renderer.screen)

        if remaining > 0:
            self.renderer.draw_countdown(remaining)
        else:
            self.mode = "game"

        self.renderer.update()
        self.clock.tick(30)
        return True

    def handle_game(self) -> bool:
        """Handle game state. Returns True if should continue."""
        events = self.input_handler.handle_events()
        
        if events["quit"]:
            return False
        
        if events["toggle_sound"]:
            self.sound_manager.toggle()
        
        if events["pause"]:
            self.mode = "paused"
            return True
        
        # Direction change
        if events["direction"]:
            self.snake.change_direction(events["direction"])
        
        # Move snake
        self.snake.move()
        
        # Check food collision
        if self.snake.head() == self.food.position():
            self.score += 1
            self.snake.grow(1)
            extra = [self.bonus_food.position()] if self.bonus_food.is_active() else None
            self.food.respawn(self.snake.body, extra)
            
            fx, fy = self.food.position()
            self.particles.emit(fx + 10, fy + 10, 10, (255, 50, 50))
            
            self.sound_manager.play('eat')
            
            if not self.bonus_food.is_active() and random.random() < BONUS_CHANCE:
                self.bonus_food.spawn(self.snake.body, [self.food.position()])
        
        # Check bonus food collision
        if self.bonus_food.is_active() and self.snake.head() == self.bonus_food.position():
            self.score += BONUS_SCORE
            self.bonus_food.deactivate()
            
            fx, fy = self.bonus_food.position()
            self.particles.emit(fx + 10, fy + 10, 20, (255, 215, 0))
            
            self.sound_manager.play('bonus')
        
        # Check bonus food expiration
        current_time = pygame.time.get_ticks()
        if self.bonus_food.is_expired(current_time):
            self.bonus_food.deactivate()
        
        self.bonus_food.update()
        self.particles.update()
        
        # Check collisions
        if self.snake.collides_with_self() or self.snake.collides_with_wall():
            self.running = False
            self.mode = "gameover"
            self.highscore_manager.add_score(self.difficulty, self.score, "Player")
            self.sound_manager.play('game_over')
            return True
        
        # Draw
        self.renderer.clear()
        self.snake.draw(self.renderer.screen)
        self.food.draw(self.renderer.screen)
        self.bonus_food.draw(self.renderer.screen)
        self.particles.draw(self.renderer.screen)
        
        highscore = self.highscore_manager.get_highest(self.difficulty)
        bonus_frac = self.bonus_food.remaining_fraction(current_time) if self.bonus_food.is_active() else 0.0
        self.renderer.draw_score(
            self.score, self.difficulty, highscore,
            self.sound_manager.is_enabled(), bonus_frac,
        )
        self.renderer.update()
        
        self.clock.tick(self._get_game_speed())
        return True

    def handle_paused(self) -> bool:
        """Handle paused state. Returns True if should continue."""
        self.renderer.draw_pause()
        self.renderer.update()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:
                    self.mode = "game"
                elif event.key == pygame.K_ESCAPE:
                    self.mode = "menu"
                elif event.key == pygame.K_m:
                    self.sound_manager.toggle()
        
        self.clock.tick(30)
        return True

    def handle_gameover(self) -> bool:
        """Handle game over state. Returns True if should continue."""
        self.renderer.draw_game_over(self.score, self.difficulty, self.highscore_manager)
        
        result = self.input_handler.wait_for_restart_or_quit()
        
        if result == "quit":
            return False
        elif result == "restart":
            self._start_countdown(self.difficulty)
        elif result == "menu":
            self.mode = "menu"
        
        return True

    def run(self) -> None:
        """Main game loop."""
        running = True
        
        while running:
            if self.mode == "menu":
                running = self.handle_menu()
            elif self.mode == "countdown":
                running = self.handle_countdown()
            elif self.mode == "game":
                running = self.handle_game()
            elif self.mode == "paused":
                running = self.handle_paused()
            elif self.mode == "gameover":
                running = self.handle_gameover()
        
        pygame.quit()
