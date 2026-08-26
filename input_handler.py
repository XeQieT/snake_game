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
                elif event.key == pygame.K_w:
                    return "UP"
                elif event.key == pygame.K_s:
                    return "DOWN"
                elif event.key == pygame.K_a:
                    return "LEFT"
                elif event.key == pygame.K_d:
                    return "RIGHT"
        return None

    @staticmethod
    def handle_events() -> dict:
        """Handle all pygame events and return action dictionary"""
        result = {
            "quit": False,
            "direction": None,
            "pause": False,
            "toggle_sound": False,
            "enter": False,
            "escape": False,
            "any_key": False
        }
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                result["quit"] = True
            elif event.type == pygame.KEYDOWN:
                result["any_key"] = True
                
                if event.key == pygame.K_UP or event.key == pygame.K_w:
                    result["direction"] = "UP"
                elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                    result["direction"] = "DOWN"
                elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
                    result["direction"] = "LEFT"
                elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                    result["direction"] = "RIGHT"
                elif event.key == pygame.K_p:
                    result["pause"] = True
                elif event.key == pygame.K_m:
                    result["toggle_sound"] = True
                elif event.key == pygame.K_RETURN or event.key == pygame.K_KP_ENTER:
                    result["enter"] = True
                elif event.key == pygame.K_ESCAPE:
                    result["escape"] = True

        return result

    @staticmethod
    def get_menu_input(menu_items: int, current_selection: int) -> tuple:
        """Handle menu navigation, returns (selection_change, action)"""
        selection = current_selection
        action = None
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return selection, "quit"
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    selection = (selection - 1) % menu_items
                elif event.key == pygame.K_DOWN:
                    selection = (selection + 1) % menu_items
                elif event.key == pygame.K_RETURN or event.key == pygame.K_KP_ENTER:
                    action = "select"
                elif event.key == pygame.K_ESCAPE:
                    action = "quit"
        
        return selection, action

    @staticmethod
    def wait_for_restart_or_quit() -> str:
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return "quit"
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN or event.key == pygame.K_KP_ENTER:
                        return "restart"
                    if event.key == pygame.K_ESCAPE:
                        return "menu"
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
