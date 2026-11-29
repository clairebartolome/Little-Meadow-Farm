
import json

import pygame

from settings import SOLID_TILES


class TileMap:

    def __init__(
        self,
        map_path,
        tileset_path,
        tileset_columns
    ):

        with open(
            map_path,
            "r",
            encoding="utf-8"
        ) as file:

            map_data = json.load(file)

        self.validate_map(map_data)

        self.name = map_data["name"]

        self.width = map_data["width"]
        self.height = map_data["height"]

        self.tile_size = map_data["tile_size"]

        self.world_width = (
            self.width * self.tile_size
        )

        self.world_height = (
            self.height * self.tile_size
        )

        self.tiles = map_data["tiles"]

        self.tileset_columns = tileset_columns

        self.tileset = pygame.image.load(
            str(tileset_path)
        ).convert_alpha()

        self.tile_images = {}
        self.obstacles = []

        self.load_tiles()

        self.create_collision_rects()

        self.map_surface = pygame.Surface(
            (
                self.world_width,
                self.world_height
            )
        ).convert()

        self.render_map()

    @staticmethod
    def validate_map(data):

        required = [
            "name",
            "width",
            "height",
            "tile_size",
            "tiles"
        ]

        for key in required:

            if key not in data:

                raise ValueError(
                    f"Missing map property: {key}"
                )

        for key in ("width", "height", "tile_size"):

            if type(data[key]) is not int or data[key] <= 0:

                raise ValueError(
                    f"Invalid map property: {key}"
                )

        if len(data["tiles"]) != data["height"]:

            raise ValueError(
                "Map height does not match tile rows"
            )

        for row in data["tiles"]:

            if len(row) != data["width"]:

                raise ValueError(
                    "Map width does not match tile columns"
                )

            for tile_id in row:

                if type(tile_id) is not int or tile_id < 0:

                    raise ValueError(
                        "Invalid tile identification number"
                    )

    def load_tiles(self):

        tile_ids = {
            tile_id
            for row in self.tiles
            for tile_id in row
        }

        for tile_id in tile_ids:

            col = tile_id % self.tileset_columns
            row = tile_id // self.tileset_columns

            rect = pygame.Rect(
                col * self.tile_size,
                row * self.tile_size,
                self.tile_size,
                self.tile_size
            )

            if not self.tileset.get_rect().contains(rect):

                raise ValueError(
                    f"Tile {tile_id} is outside the tileset"
                )

            self.tile_images[tile_id] = (
                self.tileset.subsurface(rect).copy()
            )

    def create_collision_rects(self):

        self.obstacles.clear()

        for row_index, row in enumerate(
            self.tiles
        ):

            for col_index, tile_id in enumerate(
                row
            ):

                if tile_id in SOLID_TILES:

                    obstacle = pygame.Rect(
                        col_index * self.tile_size,
                        row_index * self.tile_size,
                        self.tile_size,
                        self.tile_size
                    )

                    self.obstacles.append(obstacle)

    def render_map(self):

        for row_index, row in enumerate(
            self.tiles
        ):

            for col_index, tile_id in enumerate(
                row
            ):

                x = col_index * self.tile_size
                y = row_index * self.tile_size

                image = self.tile_images[tile_id]

                self.map_surface.blit(
                    image,
                    (x, y)
                )

    def get_tile(self, col, row):

        if (
            0 <= col < self.width
            and 0 <= row < self.height
        ):

            return self.tiles[row][col]

        return None

    def world_to_tile(self, x, y):

        return (
            int(x // self.tile_size),
            int(y // self.tile_size)
        )

    def is_solid(self, col, row):

        tile_id = self.get_tile(col, row)

        if tile_id is None:
            return True

        return tile_id in SOLID_TILES

    def draw(self, screen, camera=None):

        if camera is None:

            screen.blit(
                self.map_surface,
                (0, 0)
            )

        else:

            screen.blit(
                self.map_surface,
                camera.world_to_screen(0, 0)
            )

    def draw_collisions(self, screen, camera):

        for obstacle in self.obstacles:

            rect = camera.apply(obstacle)

            pygame.draw.rect(
                screen,
                (255, 60, 60),
                rect,
                2
            )
