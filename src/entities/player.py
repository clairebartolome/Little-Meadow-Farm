
import pygame

from settings import *

from src.utils.sprite_sheet import SpriteSheet
from src.utils.animation import Animation
from src.systems.collision import CollisionSystem


class Player:

    def __init__(self, x, y, tile_map):

        self.tile_map = tile_map

        self.position = pygame.Vector2(x, y)
        self.direction = pygame.Vector2(0, 0)

        self.speed = PLAYER_SPEED

        self.width = PLAYER_WIDTH
        self.height = PLAYER_HEIGHT

        self.facing = "down"
        self.is_moving = False

        # Character sprite rectangle
        self.rect = pygame.Rect(
            x,
            y,
            self.width,
            self.height
        )

        # Smaller rectangle around player's feet
        self.hitbox = pygame.Rect(
            0,
            0,
            PLAYER_HITBOX_WIDTH,
            PLAYER_HITBOX_HEIGHT
        )

        self.hitbox.midbottom = (
            self.rect.midbottom
        )

        self.animations = {}

        self.load_animations()

        self.image = self.animations[
            self.facing
        ].get_current_frame()

    def load_animations(self):

        sprite_sheet = SpriteSheet(
            PLAYER_SPRITE_PATH,
            SPRITE_WIDTH,
            SPRITE_HEIGHT
        )

        for row, direction in enumerate(
            SPRITE_DIRECTIONS
        ):

            frames = sprite_sheet.get_animation(
                row,
                SPRITE_COLUMNS,
                (
                    PLAYER_WIDTH,
                    PLAYER_HEIGHT
                )
            )

            self.animations[direction] = Animation(
                frames,
                ANIMATION_SPEED
            )

    def handle_input(self):

        keys = pygame.key.get_pressed()

        previous_facing = self.facing

        self.direction.update(0, 0)

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.direction.x -= 1

        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.direction.x += 1

        if keys[pygame.K_w] or keys[pygame.K_UP]:
            self.direction.y -= 1

        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            self.direction.y += 1

        if self.direction.length_squared() > 0:

            if self.direction.y < 0:
                self.facing = "up"

            elif self.direction.y > 0:
                self.facing = "down"

            elif self.direction.x < 0:
                self.facing = "left"

            elif self.direction.x > 0:
                self.facing = "right"

            self.direction = (
                self.direction.normalize()
            )

        if previous_facing != self.facing:

            self.animations[
                self.facing
            ].reset()

    def sync_rectangles(self):

        self.rect.topleft = (
            round(self.position.x),
            round(self.position.y)
        )

        self.hitbox.midbottom = (
            self.rect.midbottom
        )

    def move(self, dt):

        previous_position = self.position.copy()

        # Limit large movement steps
        dt = max(0, min(dt, 0.05))

        dx = self.direction.x * self.speed * dt
        dy = self.direction.y * self.speed * dt

        obstacles = self.tile_map.obstacles

        # ==================================
        # HORIZONTAL MOVEMENT
        # ==================================

        self.position.x += dx

        self.sync_rectangles()

        if CollisionSystem.is_blocked(
            self.hitbox,
            obstacles
        ):

            CollisionSystem.resolve_horizontal(
                self.hitbox,
                obstacles,
                dx
            )

            self.rect.midbottom = (
                self.hitbox.midbottom
            )

            self.position.x = self.rect.x

        # ==================================
        # VERTICAL MOVEMENT
        # ==================================

        self.position.y += dy

        self.sync_rectangles()

        if CollisionSystem.is_blocked(
            self.hitbox,
            obstacles
        ):

            CollisionSystem.resolve_vertical(
                self.hitbox,
                obstacles,
                dy
            )

            self.rect.midbottom = (
                self.hitbox.midbottom
            )

            self.position.y = self.rect.y

        # ==================================
        # WORLD BOUNDARIES
        # ==================================

        self.position.x = max(
            0,
            min(
                self.position.x,
                self.tile_map.world_width
                - self.width
            )
        )

        self.position.y = max(
            0,
            min(
                self.position.y,
                self.tile_map.world_height
                - self.height
            )
        )

        self.sync_rectangles()

        # Animate only when actually moving
        self.is_moving = (
            self.position.distance_squared_to(
                previous_position
            ) > 0.0001
        )

    def animate(self, dt):

        animation = self.animations[
            self.facing
        ]

        if self.is_moving:

            animation.update(dt)

        else:

            animation.reset()

        self.image = (
            animation.get_current_frame()
        )

    def update(self, dt):

        self.handle_input()
        self.move(dt)
        self.animate(dt)

    def draw(self, screen, camera):

        screen_rect = camera.apply(
            self.rect
        )

        # Player shadow
        pygame.draw.ellipse(
            screen,
            PLAYER_SHADOW_COLOR,
            (
                screen_rect.x + 2,
                screen_rect.y + self.height - 10,
                self.width - 4,
                10
            )
        )

        screen.blit(
            self.image,
            screen_rect
        )

    def draw_debug(self, screen, camera):

        pygame.draw.rect(
            screen,
            DEBUG_PLAYER_COLOR,
            camera.apply(self.rect),
            1
        )

        pygame.draw.rect(
            screen,
            DEBUG_COLLISION_COLOR,
            camera.apply(self.hitbox),
            2
        )
