
import json
import math
import random

import pygame

from settings import *


# ==========================================
# TILE GENERATION
# ==========================================

def create_tile(tile_id):

    tile = pygame.Surface((TILE_SIZE, TILE_SIZE))

    tile.fill((145, 187, 105))

    rng = random.Random(tile_id)

    def rect(color, x, y, w, h):
        pygame.draw.rect(
            tile, color, (x, y, w, h)
        )

    def circle(color, x, y, radius):
        pygame.draw.circle(
            tile, color, (x, y), radius
        )

    # Grass
    if tile_id in (TILE_GRASS, TILE_DARK_GRASS):

        if tile_id == TILE_DARK_GRASS:
            tile.fill((119, 166, 90))

        for _ in range(12):
            x = rng.randint(2, 29)
            y = rng.randint(3, 29)

            rect((104, 153, 77), x, y, 2, 3)

    # Dirt pathway
    elif tile_id == TILE_PATH:

        tile.fill((217, 191, 145))

        for _ in range(8):
            x = rng.randint(1, 29)
            y = rng.randint(1, 29)

            rect((191, 167, 126), x, y, 2, 1)

    # Farming soil
    elif tile_id == TILE_SOIL:

        tile.fill((165, 119, 79))

        for y in range(4, 32, 8):
            rect((128, 86, 53), 2, y, 28, 2)
            rect((186, 139, 93), 2, y + 2, 28, 1)

    # Water
    elif tile_id == TILE_WATER:

        tile.fill((90, 163, 195))

        for _ in range(5):
            x = rng.randint(2, 21)
            y = rng.randint(2, 29)

            rect((147, 210, 222), x, y, 8, 2)

    # Tree
    elif tile_id == TILE_TREE:

        pygame.draw.ellipse(
            tile,
            (112, 151, 80),
            (3, 23, 26, 8)
        )

        rect((125, 85, 52), 13, 17, 6, 13)
        rect((161, 116, 70), 13, 18, 2, 11)

        circle((63, 113, 59), 16, 13, 12)
        circle((85, 146, 65), 12, 10, 9)
        circle((116, 170, 80), 10, 7, 5)

    # Rock
    elif tile_id == TILE_ROCK:

        pygame.draw.polygon(
            tile,
            (103, 112, 105),
            [
                (5, 24),
                (3, 16),
                (11, 7),
                (23, 9),
                (29, 19),
                (25, 27)
            ]
        )

        pygame.draw.polygon(
            tile,
            (166, 174, 159),
            [
                (5, 16),
                (11, 8),
                (23, 10),
                (21, 18),
                (10, 21)
            ]
        )

    # Flowers
    elif tile_id == TILE_FLOWERS:

        positions = [
            (7, 9),
            (23, 11),
            (15, 24)
        ]

        colors = [
            (255, 239, 223),
            (245, 160, 178),
            (255, 220, 105)
        ]

        for (x, y), color in zip(
            positions, colors
        ):

            rect((69, 132, 62), x, y, 2, 6)

            circle(color, x, y, 4)
            circle((220, 155, 65), x, y, 1)

    # Wooden fence
    elif tile_id == TILE_FENCE:

        rect((175, 127, 78), 0, 10, 32, 5)
        rect((175, 127, 78), 0, 21, 32, 5)

        for x in (3, 24):

            rect((119, 79, 46), x, 4, 5, 28)
            rect((198, 148, 92), x, 4, 2, 26)

    # Bush
    elif tile_id == TILE_BUSH:

        circle((65, 117, 58), 8, 20, 8)
        circle((65, 117, 58), 24, 20, 8)
        circle((88, 148, 70), 16, 13, 11)

        circle((116, 170, 83), 12, 9, 5)

        circle((220, 115, 135), 8, 18, 2)
        circle((220, 115, 135), 22, 15, 2)

    return tile


# ==========================================
# FARMHOUSE GENERATION
# ==========================================

def create_house():

    house = pygame.Surface((96, 96))

    house.fill((145, 187, 105))

    # House walls
    pygame.draw.rect(
        house,
        (228, 200, 151),
        (7, 34, 82, 62)
    )

    pygame.draw.rect(
        house,
        (125, 84, 52),
        (7, 34, 82, 62),
        3
    )

    # Roof
    pygame.draw.polygon(
        house,
        (150, 65, 49),
        [
            (0, 38),
            (48, 2),
            (95, 38),
            (95, 48),
            (0, 48)
        ]
    )

    pygame.draw.polygon(
        house,
        (193, 87, 64),
        [
            (4, 36),
            (48, 6),
            (91, 36)
        ]
    )

    # Roof texture
    for y in range(18, 37, 7):

        half_width = int((y - 6) * 1.35)

        pygame.draw.line(
            house,
            (150, 65, 49),
            (48 - half_width, y),
            (48 + half_width, y),
            2
        )

    # Door
    pygame.draw.rect(
        house,
        (111, 72, 44),
        (37, 61, 23, 35)
    )

    pygame.draw.circle(
        house,
        (230, 190, 87),
        (54, 80),
        2
    )

    # Windows
    for x in (13, 66):

        pygame.draw.rect(
            house,
            (112, 76, 48),
            (x, 55, 18, 23)
        )

        pygame.draw.rect(
            house,
            (139, 204, 219),
            (x + 3, 58, 12, 17)
        )

        pygame.draw.line(
            house,
            (242, 224, 182),
            (x + 9, 58),
            (x + 9, 75),
            2
        )

        pygame.draw.line(
            house,
            (242, 224, 182),
            (x + 3, 66),
            (x + 15, 66),
            2
        )

    return house


# ==========================================
# GENERATE TILESET
# ==========================================

def generate_tileset():

    TILESETS_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    rows = math.ceil(
        TOTAL_TILES / TILESET_COLUMNS
    )

    tileset = pygame.Surface(
        (
            TILESET_COLUMNS * TILE_SIZE,
            rows * TILE_SIZE
        ),
        pygame.SRCALPHA
    )

    # Standard environment tiles
    for tile_id in range(HOUSE_TILE_START):

        tile = create_tile(tile_id)

        x = (
            tile_id % TILESET_COLUMNS
        ) * TILE_SIZE

        y = (
            tile_id // TILESET_COLUMNS
        ) * TILE_SIZE

        tileset.blit(tile, (x, y))

    # Split farmhouse into nine tiles
    house = create_house()

    for row in range(3):

        for col in range(3):

            tile_id = (
                HOUSE_TILE_START
                + row * 3
                + col
            )

            source = pygame.Rect(
                col * TILE_SIZE,
                row * TILE_SIZE,
                TILE_SIZE,
                TILE_SIZE
            )

            destination = (
                (tile_id % TILESET_COLUMNS)
                * TILE_SIZE,

                (tile_id // TILESET_COLUMNS)
                * TILE_SIZE
            )

            tileset.blit(
                house,
                destination,
                source
            )

    pygame.image.save(
        tileset,
        str(FARM_TILESET_PATH)
    )

    print("Farm tileset generated!")
    print(FARM_TILESET_PATH)


# ==========================================
# GENERATE FARM MAP
# ==========================================

def generate_map():

    MAPS_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    rng = random.Random(42)

    tiles = [
        [
            rng.choice([
                TILE_GRASS,
                TILE_GRASS,
                TILE_GRASS,
                TILE_DARK_GRASS
            ])

            for col in range(MAP_COLUMNS)
        ]

        for row in range(MAP_ROWS)
    ]

    # Horizontal pathway
    for row in range(6, 8):
        for col in range(MAP_COLUMNS):
            tiles[row][col] = TILE_PATH

    # Vertical pathway
    for row in range(6, MAP_ROWS):
        for col in range(14, 16):
            tiles[row][col] = TILE_PATH

    # Farmhouse
    for row in range(3):
        for col in range(3):

            tiles[3 + row][4 + col] = (
                HOUSE_TILE_START
                + row * 3
                + col
            )

    # Farming area
    for row in range(10, 16):
        for col in range(3, 12):
            tiles[row][col] = TILE_SOIL

    # Farm fence
    for col in range(2, 13):
        tiles[9][col] = TILE_FENCE
        tiles[16][col] = TILE_FENCE

    for row in range(10, 16):
        tiles[row][2] = TILE_FENCE

        if row != 12:
            tiles[row][12] = TILE_FENCE

    # Pond
    for row in range(11, 17):
        for col in range(20, 27):

            distance = (
                ((col - 23) / 3.5) ** 2
                + ((row - 13.5) / 3) ** 2
            )

            if distance <= 1:
                tiles[row][col] = TILE_WATER

    # Trees along the upper edge
    for col in range(1, 30, 3):
        tiles[2][col] = TILE_TREE

    # Additional trees
    tree_positions = [
        (1, 8),
        (18, 4),
        (22, 4),
        (28, 4),
        (28, 10),
        (28, 18),
        (17, 18),
        (1, 18),
        (8, 18)
    ]

    for col, row in tree_positions:
        tiles[row][col] = TILE_TREE

    # Natural decorations
    decorations = [
        TILE_FLOWERS,
        TILE_ROCK,
        TILE_BUSH
    ]

    for _ in range(45):

        col = rng.randrange(MAP_COLUMNS)
        row = rng.randrange(2, MAP_ROWS)

        if tiles[row][col] in (
            TILE_GRASS,
            TILE_DARK_GRASS
        ):

            tiles[row][col] = rng.choice(
                decorations
            )

    # Keep player spawn area clear
    for row in range(6, 8):
        for col in range(14, 17):
            tiles[row][col] = TILE_PATH


    # ======================================
    # EXTENDED FARM ENVIRONMENT
    # ======================================

    # Eastern pathway
    for row in range(7, MAP_ROWS - 2):
        for col in range(38, 40):
            tiles[row][col] = TILE_PATH

    # Southern pathway
    for row in range(25, 27):
        for col in range(14, MAP_COLUMNS):
            tiles[row][col] = TILE_PATH

    # Secondary farming area
    for row in range(29, 36):
        for col in range(20, 32):
            tiles[row][col] = TILE_SOIL

    # Large eastern pond
    for row in range(12, 22):
        for col in range(44, 56):

            distance = (
                ((col - 49.5) / 6) ** 2
                + ((row - 16.5) / 5) ** 2
            )

            if distance <= 1:
                tiles[row][col] = TILE_WATER

    # Southern woodland
    for row in range(29, 38):
        for col in range(43, 58):

            if rng.random() < 0.35:

                tiles[row][col] = TILE_TREE

            elif rng.random() < 0.15:

                tiles[row][col] = TILE_ROCK

    # Trees around the world boundary
    for row in range(2, MAP_ROWS - 1):

        if row % 3 == 0:

            tiles[row][0] = TILE_TREE
            tiles[row][MAP_COLUMNS - 1] = TILE_TREE

    # Additional flowers and bushes
    for _ in range(150):

        col = rng.randrange(MAP_COLUMNS)
        row = rng.randrange(2, MAP_ROWS)

        if tiles[row][col] in (
            TILE_GRASS,
            TILE_DARK_GRASS
        ):

            tiles[row][col] = rng.choice([
                TILE_FLOWERS,
                TILE_BUSH,
                TILE_ROCK,
                TILE_GRASS
            ])

    # Ensure the starting area is clear
    for row in range(6, 9):
        for col in range(14, 18):

            tiles[row][col] = TILE_PATH


    map_data = {
        "name": "Little Meadow Farm",
        "width": MAP_COLUMNS,
        "height": MAP_ROWS,
        "tile_size": TILE_SIZE,
        "tiles": tiles
    }

    with open(
        FARM_MAP_PATH,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            map_data,
            file,
            indent=4
        )

    print("Farm map generated!")
    print(FARM_MAP_PATH)


# ==========================================
# MAIN GENERATOR
# ==========================================

if __name__ == "__main__":

    pygame.init()

    generate_tileset()
    generate_map()

    pygame.quit()

    print("All farm assets generated successfully!")
