from typing import List, Protocol
import random
import pygame
from constants import CELL_SIZE, WIDTH, HEIGHT, GREEN, RED


class ISnake(Protocol):
    def head(self) -> List[int]: ...
    def move(self) -> None: ...
    def change_direction(self, direction: str) -> None: ...
    def shrink(self) -> None: ...
    def collides_with_self(self) -> bool: ...
    def collides_with_wall(self) -> bool: ...
    def draw(self, surface: pygame.Surface) -> None: ...


class Snake:
    def __init__(self, start_pos: List[int]):
        self.body = [start_pos[:]]
        self.direction = "RIGHT"
        self.next_direction = "RIGHT"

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

    def shrink(self) -> None:
        self.body.pop()

    def collides_with_self(self) -> bool:
        return self.head() in self.body[1:]

    def collides_with_wall(self) -> bool:
        x, y = self.head()
        return x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT

    def draw(self, surface: pygame.Surface) -> None:
        for segment in self.body:
            pygame.draw.rect(surface, GREEN,
                             (segment[0], segment[1], CELL_SIZE, CELL_SIZE))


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

    def respawn(self, occupied_positions: List[List[int]]) -> None:
        while True:
            x = random.randrange(0, WIDTH, CELL_SIZE)
            y = random.randrange(0, HEIGHT, CELL_SIZE)
            if [x, y] not in occupied_positions:
                self._position = [x, y]
                break

    def draw(self, surface: pygame.Surface) -> None:
        pygame.draw.rect(surface, RED,
                         (self._position[0], self._position[1], CELL_SIZE, CELL_SIZE))