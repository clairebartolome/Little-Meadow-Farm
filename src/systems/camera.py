
import pygame


class Camera:

    def __init__(
        self,
        world_width,
        world_height,
        viewport_width,
        viewport_height,
        top_offset=0
    ):

        self.world_width = world_width
        self.world_height = world_height

        self.viewport_width = viewport_width
        self.viewport_height = viewport_height

        self.top_offset = top_offset

        self.offset = pygame.Vector2(0, 0)

    def update(self, target):

        # Centre camera on target
        x = (
            target.centerx
            - self.viewport_width / 2
        )

        y = (
            target.centery
            - self.viewport_height / 2
        )

        # Maximum camera movement
        max_x = max(
            0,
            self.world_width
            - self.viewport_width
        )

        max_y = max(
            0,
            self.world_height
            - self.viewport_height
        )

        # Prevent camera moving beyond world
        self.offset.x = max(
            0,
            min(x, max_x)
        )

        self.offset.y = max(
            0,
            min(y, max_y)
        )

    def apply(self, rect):

        return rect.move(
            -round(self.offset.x),
            self.top_offset - round(self.offset.y)
        )

    def world_to_screen(self, x, y):

        return (
            round(x - self.offset.x),
            round(
                y - self.offset.y
                + self.top_offset
            )
        )

    def screen_to_world(self, x, y):

        return (
            x + round(self.offset.x),
            y + round(self.offset.y)
            - self.top_offset
        )
