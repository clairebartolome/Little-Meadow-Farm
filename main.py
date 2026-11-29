
import pygame

from settings import *

from src.scenes.main_menu import MainMenu
from src.scenes.game_scene import GameScene
from src.scenes.settings_menu import SettingsMenu


def main():

    # Initialise Pygame
    pygame.init()

    # Create game window
    screen = pygame.display.set_mode(
        (SCREEN_WIDTH, SCREEN_HEIGHT)
    )

    pygame.display.set_caption(GAME_TITLE)

    # Game clock
    clock = pygame.time.Clock()

    # Initialise game scenes
    scenes = {
        "menu": MainMenu(),
        "settings": SettingsMenu()
    }

    current_scene = "menu"

    running = True

    # Main game loop
    while running:

        dt = min(clock.tick(FPS) / 1000, 0.05)

        # Handle events
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False
                break

            next_scene = scenes[
                current_scene
            ].handle_event(event)

            # Exit game
            if next_scene == "quit":
                running = False
                break

            # Start a new game
            elif next_scene == "game":

                scenes["game"] = GameScene()
                current_scene = "game"

            # Switch between menus
            elif next_scene in scenes:

                current_scene = next_scene

        if not running:
            break

        # Update gameplay
        if current_scene == "game":

            scenes["game"].update(dt)

        # Draw active scene
        scenes[current_scene].draw(screen)

        # Update display
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
