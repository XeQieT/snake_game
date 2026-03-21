import pygame
import sys
from typing import Optional

class InputHandler:
    @staticmethod
    def get_events() -> list:
        return pygame.event.get()

    @staticmethod
    def get_quit() -> bool:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return True
        return False

    @staticmethod
    def get_direction() -> Optional[str]:
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    return "UP"
                elif event.key == pygame.K_DOWN:
                    return "DOWN"
                elif event.key == pygame.K_LEFT:
                    return "LEFT"
                elif event.key == pygame.K_RIGHT:
                    return "RIGHT"
        return None

    @staticmethod
    def wait_for_restart_or_quit() -> str:
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return "quit"
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        return "restart"
                    if event.key == pygame.K_q:
                        return "quit"

    @staticmethod
    def wait_for_any_key() -> None:
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    return