
import pygame

from settings import *

from src.entities.player import Player
from src.systems.tile_map import TileMap
from src.systems.camera import Camera


class GameScene:

    def __init__(self):

        self.font = pygame.font.Font(None, 30)
        self.small_font = pygame.font.Font(None, 24)

        # Player statistics
        self.day = STARTING_DAY
        self.money = STARTING_MONEY
        self.energy = PLAYER_MAX_ENERGY
        self.seeds = STARTING_SEEDS
        self.season = "Spring"

        # Load farm map
        self.farm_map = TileMap(
            FARM_MAP_PATH,
            FARM_TILESET_PATH,
            TILESET_COLUMNS
        )

        # Create player
        self.player = Player(
            PLAYER_START_X,
            PLAYER_START_Y,
            self.farm_map
        )

        # Create camera
        self.camera = Camera(
            self.farm_map.world_width,
            self.farm_map.world_height,
            VIEWPORT_WIDTH,
            VIEWPORT_HEIGHT,
            HUD_HEIGHT
        )

        self.camera.update(self.player.rect)

        # Debug mode
        self.show_debug = False

    # ==========================================
    # UPDATE GAME
    # ==========================================

    def update(self, dt):

        self.player.update(dt)

        self.camera.update(
            self.player.rect
        )

    # ==========================================
    # PLAYER INFORMATION BAR
    # ==========================================

    def draw_hud(self, screen):

        pygame.draw.rect(
            screen,
            CREAM,
            (0, 0, SCREEN_WIDTH, HUD_HEIGHT)
        )

        pygame.draw.line(
            screen,
            BROWN,
            (0, HUD_HEIGHT - 2),
            (SCREEN_WIDTH, HUD_HEIGHT - 2),
            2
        )

        information = [
            f"Day: {self.day}",
            f"Season: {self.season}",
            f"Gold: {self.money}",
            f"Energy: {self.energy}",
            f"Seeds: {self.seeds}"
        ]

        for index, text in enumerate(information):

            surface = self.small_font.render(
                text,
                True,
                BROWN
            )

            screen.blit(
                surface,
                (20 + index * 185, 20)
            )

    # ==========================================
    # DEBUG MODE
    # ==========================================

    def draw_debug(self, screen):

        # Draw environment collision rectangles
        self.farm_map.draw_collisions(
            screen,
            self.camera
        )

        # Draw player hitbox
        self.player.draw_debug(
            screen,
            self.camera
        )

        # Determine current tile
        col, row = self.farm_map.world_to_tile(
            self.player.hitbox.centerx,
            self.player.hitbox.bottom - 1
        )

        tile_id = self.farm_map.get_tile(
            col,
            row
        )

        # Highlight current tile
        tile_rect = pygame.Rect(
            col * TILE_SIZE,
            row * TILE_SIZE,
            TILE_SIZE,
            TILE_SIZE
        )

        pygame.draw.rect(
            screen,
            DEBUG_TILE_COLOR,
            self.camera.apply(tile_rect),
            2
        )

        # Debug information
        information = [
            f"World X: {int(self.player.position.x)}",
            f"World Y: {int(self.player.position.y)}",
            f"Tile: ({col}, {row})",
            f"Tile ID: {tile_id}",
            f"Facing: {self.player.facing}",
            f"Camera X: {int(self.camera.offset.x)}",
            f"Camera Y: {int(self.camera.offset.y)}",
            f"Obstacles: {len(self.farm_map.obstacles)}"
        ]

        # Debug panel
        panel = pygame.Surface(
            (220, 220),
            pygame.SRCALPHA
        )

        panel.fill((0, 0, 0, 175))

        screen.blit(panel, (10, 70))

        for index, text in enumerate(information):

            surface = self.small_font.render(
                text,
                True,
                WHITE
            )

            screen.blit(
                surface,
                (20, 80 + index * 25)
            )

    # ==========================================
    # KEYBOARD INSTRUCTIONS
    # ==========================================

    def draw_controls(self, screen):

        instructions = (
            "WASD / Arrows: Move | "
            "F3: Debug | ESC: Menu"
        )

        surface = self.small_font.render(
            instructions,
            True,
            WHITE
        )

        rect = surface.get_rect(
            center=(
                SCREEN_WIDTH // 2,
                SCREEN_HEIGHT - 25
            )
        )

        pygame.draw.rect(
            screen,
            BROWN,
            rect.inflate(20, 12),
            border_radius=5
        )

        screen.blit(surface, rect)

    # ==========================================
    # DRAW GAME
    # ==========================================

    def draw(self, screen):

        screen.fill(GRASS)

        # Gameplay viewport
        viewport = pygame.Rect(
            0,
            HUD_HEIGHT,
            VIEWPORT_WIDTH,
            VIEWPORT_HEIGHT
        )

        screen.set_clip(viewport)

        # Draw farm environment
        self.farm_map.draw(
            screen,
            self.camera
        )

        # Draw animated player
        self.player.draw(
            screen,
            self.camera
        )

        # Draw debug information
        if self.show_debug:

            self.draw_debug(screen)

        # Restore full-screen drawing
        screen.set_clip(None)

        # Draw user interface
        self.draw_hud(screen)
        self.draw_controls(screen)

    # ==========================================
    # HANDLE EVENTS
    # ==========================================

    def handle_event(self, event):

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:

                return "menu"

            if event.key == pygame.K_F3:

                self.show_debug = (
                    not self.show_debug
                )

        return None
