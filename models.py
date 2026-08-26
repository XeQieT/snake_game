from typing import List, Protocol, Optional
import random
import pygame
from constants import CELL_SIZE, WIDTH, HEIGHT, GREEN, GREEN_DARK, RED, GOLD, PURPLE, WHITE, BLACK
import math


class ISnake(Protocol):
    def head(self) -> List[int]: ...
    def move(self) -> None: ...
    def change_direction(self, direction: str) -> None: ...
    def grow(self) -> None: ...
    def collides_with_self(self) -> bool: ...
    def collides_with_wall(self) -> bool: ...
    def draw(self, surface: pygame.Surface) -> None: ...


class Snake:
    def __init__(self, start_pos: List[int]):
        self.body = [start_pos[:]]
        self.direction = "RIGHT"
        self.next_direction = "RIGHT"
        self.growing = 0
        self.length = 1

    def head(self) -> List[int]:
        return self.body[0]

    def change_direction(self, new_dir: str) -> None:
        opposites = {"UP": "DOWN", "DOWN": "UP",
                     "LEFT": "RIGHT", "RIGHT": "LEFT"}
        if new_dir != opposites.get(self.direction):
            self.next_direction = new_dir

    def move(self) -> None:
        self.direction = self.next_direction
        head = self.head().copy()

        if self.direction == "UP":
            head[1] -= CELL_SIZE
        elif self.direction == "DOWN":
            head[1] += CELL_SIZE
        elif self.direction == "LEFT":
            head[0] -= CELL_SIZE
        elif self.direction == "RIGHT":
            head[0] += CELL_SIZE

        self.body.insert(0, head)
        
        if self.growing > 0:
            self.growing -= 1
        else:
            self.body.pop()
        self.length = len(self.body)

    def grow(self, amount: int = 1) -> None:
        self.growing += amount

    def collides_with_self(self) -> bool:
        return self.head() in self.body[1:]

    def collides_with_wall(self) -> bool:
        x, y = self.head()
        return x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT

    def draw(self, surface: pygame.Surface) -> None:
        for i, segment in enumerate(self.body):
            # Gradient effect for snake body
            progress = i / max(len(self.body) - 1, 1)
            color = self._interpolate_color(GREEN, GREEN_DARK, progress)
            
            # Main segment
            pygame.draw.rect(surface, color,
                           (segment[0] + 1, segment[1] + 1, CELL_SIZE - 2, CELL_SIZE - 2))
            
            # Highlight
            highlight = tuple(min(c + 30, 255) for c in color)
            pygame.draw.rect(surface, highlight,
                           (segment[0] + 2, segment[1] + 2, 4, 4))
        
        # Draw eyes on head
        head = self.head()
        eye_size = 4
        if self.direction == "RIGHT":
            pygame.draw.circle(surface, WHITE, (head[0] + CELL_SIZE - 5, head[1] + 6), eye_size)
            pygame.draw.circle(surface, WHITE, (head[0] + CELL_SIZE - 5, head[1] + CELL_SIZE - 6), eye_size)
            pygame.draw.circle(surface, BLACK, (head[0] + CELL_SIZE - 4, head[1] + 6), 2)
            pygame.draw.circle(surface, BLACK, (head[0] + CELL_SIZE - 4, head[1] + CELL_SIZE - 6), 2)
        elif self.direction == "LEFT":
            pygame.draw.circle(surface, WHITE, (head[0] + 5, head[1] + 6), eye_size)
            pygame.draw.circle(surface, WHITE, (head[0] + 5, head[1] + CELL_SIZE - 6), eye_size)
            pygame.draw.circle(surface, BLACK, (head[0] + 6, head[1] + 6), 2)
            pygame.draw.circle(surface, BLACK, (head[0] + 6, head[1] + CELL_SIZE - 6), 2)
        elif self.direction == "UP":
            pygame.draw.circle(surface, WHITE, (head[0] + 6, head[1] + 5), eye_size)
            pygame.draw.circle(surface, WHITE, (head[0] + CELL_SIZE - 6, head[1] + 5), eye_size)
            pygame.draw.circle(surface, BLACK, (head[0] + 6, head[1] + 6), 2)
            pygame.draw.circle(surface, BLACK, (head[0] + CELL_SIZE - 6, head[1] + 6), 2)
        else:  # DOWN
            pygame.draw.circle(surface, WHITE, (head[0] + 6, head[1] + CELL_SIZE - 5), eye_size)
            pygame.draw.circle(surface, WHITE, (head[0] + CELL_SIZE - 6, head[1] + CELL_SIZE - 5), eye_size)
            pygame.draw.circle(surface, BLACK, (head[0] + 6, head[1] + CELL_SIZE - 4), 2)
            pygame.draw.circle(surface, BLACK, (head[0] + CELL_SIZE - 6, head[1] + CELL_SIZE - 4), 2)
    
    def _interpolate_color(self, color1: tuple, color2: tuple, factor: float) -> tuple:
        return tuple(int(c1 + (c2 - c1) * factor) for c1, c2 in zip(color1, color2))


class IFood(Protocol):
    def position(self) -> List[int]: ...
    def respawn(self, occupied_positions: List[List[int]]) -> None: ...
    def draw(self, surface: pygame.Surface) -> None: ...


class Food:
    def __init__(self):
        self._position = [0, 0]
        self.respawn([])

    def position(self) -> List[int]:
        return self._position

    def respawn(self, occupied_positions: List[List[int]], extra_blocked: Optional[List[List[int]]] = None) -> None:
        blocked = set(tuple(p) for p in occupied_positions)
        if extra_blocked:
            blocked.update(tuple(p) for p in extra_blocked)
        while True:
            x = random.randrange(0, WIDTH, CELL_SIZE)
            y = random.randrange(0, HEIGHT, CELL_SIZE)
            if (x, y) not in blocked:
                self._position = [x, y]
                break

    def draw(self, surface: pygame.Surface) -> None:
        x, y = self._position
        # Shadow
        pygame.draw.ellipse(surface, (150, 50, 50),
                          (x + 2, y + 4, CELL_SIZE - 2, CELL_SIZE - 4))
        # Apple body
        pygame.draw.ellipse(surface, RED,
                          (x + 1, y + 1, CELL_SIZE - 2, CELL_SIZE - 2))
        # Highlight
        pygame.draw.ellipse(surface, (255, 100, 100),
                          (x + 4, y + 3, 6, 6))
        # Stem
        pygame.draw.line(surface, (100, 60, 30),
                        x + CELL_SIZE // 2, y + 2,
                        x + CELL_SIZE // 2, y + 6, 2)


class BonusFood:
    def __init__(self):
        self._position = [0, 0]
        self._active = False
        self._spawn_time = 0
        self._pulse = 0
    
    def position(self) -> List[int]:
        return self._position
    
    def is_active(self) -> bool:
        return self._active
    
    def spawn(self, occupied_positions: List[List[int]], extra_blocked: Optional[List[List[int]]] = None) -> bool:
        blocked = set(tuple(p) for p in occupied_positions)
        if extra_blocked:
            blocked.update(tuple(p) for p in extra_blocked)
        while True:
            x = random.randrange(0, WIDTH, CELL_SIZE)
            y = random.randrange(0, HEIGHT, CELL_SIZE)
            if (x, y) not in blocked:
                self._position = [x, y]
                self._active = True
                self._spawn_time = pygame.time.get_ticks()
                self._pulse = 0
                return True
    
    def update(self) -> None:
        if self._active:
            self._pulse = (self._pulse + 0.15) % (2 * math.pi)
    
    def is_expired(self, current_time: int) -> bool:
        from constants import BONUS_DURATION
        if not self._active:
            return False
        return current_time - self._spawn_time > BONUS_DURATION
    
    def remaining_fraction(self, current_time: int) -> float:
        if not self._active:
            return 0.0
        from constants import BONUS_DURATION
        elapsed = current_time - self._spawn_time
        return max(0.0, 1.0 - elapsed / BONUS_DURATION)

    def deactivate(self) -> None:
        self._active = False

    def draw(self, surface: pygame.Surface) -> None:
        if not self._active:
            return
        
        from constants import BONUS_DURATION, GOLD
        x, y = self._position
        elapsed = pygame.time.get_ticks() - self._spawn_time
        remaining = 1 - (elapsed / BONUS_DURATION)
        
        # Pulsing effect
        pulse_size = int(3 * math.sin(self._pulse))
        size = CELL_SIZE - 4 + pulse_size
        
        # Glow effect
        glow_alpha = int(100 * remaining)
        glow_color = (*GOLD[:3], glow_alpha)
        
        pygame.draw.rect(surface, GOLD,
                        (x + 2 - pulse_size, y + 2 - pulse_size,
                         size + pulse_size * 2, size + pulse_size * 2),
                        border_radius=4)
        
        # Star shape
        center_x = x + CELL_SIZE // 2
        center_y = y + CELL_SIZE // 2
        
        # Draw star
        points = []
        for i in range(5):
            angle = math.radians(i * 72 - 90)
            inner_angle = math.radians(i * 72 - 54)
            points.append((center_x + int(7 * math.cos(angle)),
                          center_y + int(7 * math.sin(angle))))
            points.append((center_x + int(3 * math.cos(inner_angle)),
                          center_y + int(3 * math.sin(inner_angle))))
        
        pygame.draw.polygon(surface, GOLD, points)


class Particle:
    def __init__(self, x: float, y: float, color: tuple, velocity: tuple = None):
        self.x = x
        self.y = y
        self.color = color
        self.vx = velocity[0] if velocity else random.uniform(-2, 2)
        self.vy = velocity[1] if velocity else random.uniform(-3, -1)
        self.life = 1.0
        self.decay = random.uniform(0.02, 0.05)
        self.size = random.randint(2, 5)
    
    def update(self) -> bool:
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.1  # gravity
        self.life -= self.decay
        return self.life > 0
    
    def draw(self, surface: pygame.Surface) -> None:
        alpha = int(255 * self.life)
        size = int(self.size * self.life)
        if size > 0:
            pygame.draw.circle(surface, self.color,
                             (int(self.x), int(self.y)), size)


class ParticleSystem:
    def __init__(self):
        self.particles: List[Particle] = []
    
    def emit(self, x: int, y: int, count: int, color: tuple, burst: bool = True) -> None:
        for _ in range(count):
            if burst:
                vx = random.uniform(-4, 4)
                vy = random.uniform(-4, 4)
            else:
                vx = random.uniform(-1, 1)
                vy = random.uniform(-3, 0)
            self.particles.append(Particle(x, y, color, (vx, vy)))
    
    def update(self) -> None:
        self.particles = [p for p in self.particles if p.update()]
    
    def draw(self, surface: pygame.Surface) -> None:
        for particle in self.particles:
            particle.draw(surface)
