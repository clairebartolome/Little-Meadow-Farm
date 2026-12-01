
from pathlib import Path

import random
import math

from PIL import Image, ImageDraw, ImageFont

import numpy as np
import soundfile as sf


# ==========================================
# PROJECT CONFIGURATION
# ==========================================

ROOT = Path(__file__).resolve().parent

ASSETS_DIR = ROOT / "assets"

CREATED = 0
PRESERVED = 0

OVERWRITE_EXISTING = False


# ==========================================
# COLOUR PALETTE
# ==========================================

TRANSPARENT = (0, 0, 0, 0)

GRASS = (120, 170, 85)
DARK_GRASS = (90, 140, 65)
LIGHT_GRASS = (145, 190, 100)

BROWN = (100, 65, 40)
SOIL = (139, 95, 60)

CREAM = (255, 245, 220)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

SKIN = (245, 200, 155)
HAIR = (95, 60, 35)

HAT = (235, 194, 115)
HAT_SHADOW = (190, 140, 75)

BLUE_SHIRT = (75, 130, 180)
PINK_SHIRT = (180, 100, 135)

TROUSERS = (65, 70, 110)

METAL = (150, 160, 170)


# ==========================================
# IMAGE GENERATION SETTINGS
# ==========================================

TILE_SIZE = 32

SPRITE_WIDTH = 16
SPRITE_HEIGHT = 24

SPRITE_COLUMNS = 4
SPRITE_ROWS = 4

SCREEN_WIDTH = 960
SCREEN_HEIGHT = 640

SAMPLE_RATE = 22050


# ==========================================
# CREATE IMAGE CANVAS
# ==========================================

def canvas(width=32, height=32,
           background=TRANSPARENT):

    image = Image.new(
        "RGBA",
        (width, height),
        background
    )

    draw = ImageDraw.Draw(image)

    return image, draw


# ==========================================
# SAVE ASSET SAFELY
# ==========================================

def save_asset(relative_path, writer):

    global CREATED
    global PRESERVED

    path = ASSETS_DIR / relative_path

    if path.exists() and not OVERWRITE_EXISTING:

        PRESERVED += 1

        print(f"PRESERVED: {relative_path}")

        return

    path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    writer(path)

    CREATED += 1

    print(f"CREATED: {relative_path}")


def save_image(relative_path, image):

    save_asset(
        relative_path,
        lambda path: image.save(path)
    )

# ==========================================
# FARMER SPRITE GENERATOR
# ==========================================

def create_farmer(
        direction=0,
        frame=0,
        female=False,
        shirt=BLUE_SHIRT,
        action="walking"):

    image, draw = canvas(
        SPRITE_WIDTH,
        SPRITE_HEIGHT
    )

    step = frame % 2

    if action == "idle":
        step = 0

    # Character shadow
    draw.ellipse(
        (2, 21, 13, 23),
        fill=(60, 65, 45, 100)
    )

    # Left leg
    draw.rectangle(
        (4, 17, 7, 21 - step),
        fill=TROUSERS
    )

    # Right leg
    draw.rectangle(
        (9, 17, 12, 20 + step),
        fill=TROUSERS
    )

    # Shoes
    draw.rectangle(
        (3, 21 - step, 7, 22 - step),
        fill=BROWN
    )

    draw.rectangle(
        (9, 20 + step, 13, 21 + step),
        fill=BROWN
    )

    # Shirt
    draw.rectangle(
        (3, 11, 12, 18),
        fill=shirt
    )

    # Overalls
    draw.rectangle(
        (5, 15, 10, 19),
        fill=TROUSERS
    )

    # Left arm
    draw.rectangle(
        (1, 12 + step, 3, 17 + step),
        fill=SKIN
    )

    # Right arm
    draw.rectangle(
        (12, 12 - step, 14, 17 - step),
        fill=SKIN
    )

    # Hair
    draw.rectangle(
        (3, 4, 12, 11),
        fill=HAIR
    )

    # Longer hair for female farmer
    if female:

        draw.rectangle(
            (2, 7, 4, 14),
            fill=HAIR
        )

        draw.rectangle(
            (11, 7, 13, 14),
            fill=HAIR
        )

    # Face
    if direction != 3:

        draw.rectangle(
            (4, 5, 11, 10),
            fill=SKIN
        )

        # Facing down
        if direction == 0:
            eyes = [6, 10]

        # Facing left
        elif direction == 1:
            eyes = [5]

        # Facing right
        else:
            eyes = [10]

        for x in eyes:

            draw.point(
                (x, 7),
                fill=(45, 35, 30)
            )

    # Straw hat brim
    draw.rectangle(
        (1, 3, 14, 5),
        fill=HAT_SHADOW
    )

    # Top of hat
    draw.rectangle(
        (4, 0, 11, 3),
        fill=HAT
    )

    # Hat ribbon
    draw.line(
        (4, 3, 11, 3),
        fill=BROWN
    )

    # Tool animation
    if action in (
        "fishing",
        "harvesting",
        "using_tools"
    ):

        draw.line(
            (12, 15, 15, 7 + frame % 3),
            fill=(150, 110, 60),
            width=1
        )

        draw.point(
            (15, 7 + frame % 3),
            fill=METAL
        )

    # Sleeping animation
    if action == "sleeping":

        image = image.rotate(
            90,
            expand=True
        )

        image = image.resize(
            (SPRITE_WIDTH, SPRITE_HEIGHT),
            Image.Resampling.NEAREST
        )

    return image


# ==========================================
# CHARACTER SPRITE SHEETS
# ==========================================

def create_sprite_sheet(
        female=False,
        shirt=BLUE_SHIRT,
        action="walking"):

    sheet_width = (
        SPRITE_WIDTH * SPRITE_COLUMNS
    )

    sheet_height = (
        SPRITE_HEIGHT * SPRITE_ROWS
    )

    sheet, _ = canvas(
        sheet_width,
        sheet_height
    )

    for row in range(SPRITE_ROWS):

        for column in range(SPRITE_COLUMNS):

            sprite = create_farmer(
                direction=row,
                frame=column,
                female=female,
                shirt=shirt,
                action=action
            )

            sheet.paste(
                sprite,
                (
                    column * SPRITE_WIDTH,
                    row * SPRITE_HEIGHT
                )
            )

    return sheet


# ==========================================
# GENERATE FARMER CHARACTERS
# ==========================================

save_image(
    "characters/farmer.png",
    create_sprite_sheet()
)

save_image(
    "characters/male_farmer.png",
    create_sprite_sheet(
        female=False,
        shirt=BLUE_SHIRT
    )
)

save_image(
    "characters/female_farmer.png",
    create_sprite_sheet(
        female=True,
        shirt=PINK_SHIRT
    )
)


# ==========================================
# GENERATE CHARACTER ANIMATIONS
# ==========================================

ACTIONS = [
    "idle",
    "walking",
    "running",
    "sleeping",
    "fishing",
    "harvesting",
    "using_tools"
]

for action in ACTIONS:

    sheet = create_sprite_sheet(
        action=action
    )

    save_image(
        f"characters/animations/{action}.png",
        sheet
    )


# ==========================================
# CHARACTER PORTRAITS
# ==========================================

def create_portrait(female=False):

    portrait, draw = canvas(
        96,
        96,
        (238, 220, 183)
    )

    shirt = (
        PINK_SHIRT
        if female
        else BLUE_SHIRT
    )

    sprite = create_farmer(
        direction=0,
        frame=0,
        female=female,
        shirt=shirt,
        action="idle"
    )

    sprite = sprite.resize(
        (64, 96),
        Image.Resampling.NEAREST
    )

    portrait.alpha_composite(
        sprite,
        (16, 0)
    )

    return portrait


save_image(
    "characters/portraits/male_farmer.png",
    create_portrait(False)
)

save_image(
    "characters/portraits/female_farmer.png",
    create_portrait(True)
)


# ==========================================
# NPC CHARACTER CONFIGURATION
# ==========================================

NPCS = {
    "shopkeeper": {
        "female": True,
        "shirt": (175, 90, 60)
    },

    "blacksmith": {
        "female": False,
        "shirt": (90, 90, 100)
    },

    "fisherman": {
        "female": False,
        "shirt": (60, 130, 135)
    },

    "carpenter": {
        "female": False,
        "shirt": (150, 110, 70)
    },

    "doctor": {
        "female": True,
        "shirt": (220, 220, 210)
    },

    "villagers": {
        "female": True,
        "shirt": (130, 90, 160)
    }
}


# ==========================================
# GENERATE NPC SPRITE SHEETS
# ==========================================

for npc_name, npc_data in NPCS.items():

    sheet = create_sprite_sheet(
        female=npc_data["female"],
        shirt=npc_data["shirt"],
        action="walking"
    )

    save_image(
        f"npcs/{npc_name}/sprite.png",
        sheet
    )


# ==========================================
# BUILDING GENERATOR
# ==========================================

def create_building(
        width=96,
        height=96,
        wall=(225, 190, 140),
        roof=(150, 65, 45)):

    image, draw = canvas(
        width,
        height
    )

    # Building walls
    draw.rectangle(
        (
            8,
            height // 3,
            width - 9,
            height - 5
        ),
        fill=wall,
        outline=BROWN,
        width=2
    )

    # Roof
    draw.polygon(
        [
            (1, height // 3 + 5),
            (width // 2, 2),
            (width - 2, height // 3 + 5)
        ],
        fill=roof,
        outline=BROWN
    )

    # Front door
    draw.rectangle(
        (
            width // 2 - 8,
            height - 29,
            width // 2 + 8,
            height - 5
        ),
        fill=BROWN
    )

    # Left window
    draw.rectangle(
        (
            15,
            height // 2,
            29,
            height // 2 + 14
        ),
        fill=(150, 210, 230),
        outline=BROWN
    )

    # Right window
    draw.rectangle(
        (
            width - 30,
            height // 2,
            width - 16,
            height // 2 + 14
        ),
        fill=(150, 210, 230),
        outline=BROWN
    )

    # Door handle
    draw.ellipse(
        (
            width // 2 + 3,
            height - 18,
            width // 2 + 5,
            height - 16
        ),
        fill=(220, 190, 100)
    )

    return image


# ==========================================
# BUILDING CONFIGURATION
# ==========================================

BUILDINGS = {
    "farmhouse": (150, 65, 45),
    "barn": (184, 76, 66),
    "chicken_coop": (164, 123, 69),
    "greenhouse": (92, 157, 136),
    "general_store": (82, 124, 170),
    "blacksmith": (102, 104, 116),
    "clinic": (112, 166, 182),
    "bakery": (176, 128, 102),
    "fishing_shop": (77, 137, 137)
}


# ==========================================
# GENERATE BUILDINGS
# ==========================================

for building_name, roof_color in BUILDINGS.items():

    image = create_building(
        roof=roof_color
    )

    save_image(
        f"buildings/{building_name}.png",
        image
    )


# ==========================================
# TILE GENERATOR
# ==========================================

def create_tile(tile_id, grass=GRASS):

    image, draw = canvas(
        TILE_SIZE,
        TILE_SIZE,
        grass
    )

    rng = random.Random(tile_id + 42)

    # Dark grass
    if tile_id == 1:

        dark = tuple(
            max(0, color - 15)
            for color in grass
        )

        draw.rectangle(
            (0, 0, 31, 31),
            fill=dark
        )

    # Grass texture
    if tile_id in (0, 1, 5, 6, 7, 8, 9):

        for _ in range(12):

            x = rng.randrange(32)
            y = rng.randrange(32)

            draw.line(
                (x, y, x, min(31, y + 2)),
                fill=DARK_GRASS
            )

    # Dirt path
    if tile_id == 2:

        draw.rectangle(
            (0, 0, 31, 31),
            fill=(210, 185, 140)
        )

        draw.line(
            (3, 8, 8, 8),
            fill=(180, 150, 110)
        )

        draw.line(
            (21, 22, 27, 22),
            fill=(180, 150, 110)
        )

    # Farming soil
    elif tile_id == 3:

        draw.rectangle(
            (0, 0, 31, 31),
            fill=SOIL
        )

        for y in range(4, 32, 8):

            draw.line(
                (2, y, 29, y),
                fill=BROWN,
                width=2
            )

    # Water
    elif tile_id == 4:

        draw.rectangle(
            (0, 0, 31, 31),
            fill=(70, 150, 210)
        )

        draw.line(
            (3, 8, 12, 8),
            fill=(150, 210, 230)
        )

        draw.line(
            (18, 22, 28, 22),
            fill=(150, 210, 230)
        )

    # Tree
    elif tile_id == 5:

        draw.rectangle(
            (13, 17, 18, 30),
            fill=BROWN
        )

        draw.ellipse(
            (2, 1, 29, 24),
            fill=(55, 110, 55),
            outline=DARK_GRASS
        )

        draw.ellipse(
            (5, 2, 22, 16),
            fill=(100, 155, 65)
        )

    # Rock
    elif tile_id == 6:

        draw.polygon(
            [
                (4, 25),
                (6, 12),
                (15, 5),
                (26, 10),
                (30, 24),
                (20, 29)
            ],
            fill=(125, 130, 135),
            outline=(80, 85, 90)
        )

        draw.line(
            (8, 12, 16, 8, 24, 12),
            fill=(185, 190, 195),
            width=2
        )

    # Flowers
    elif tile_id == 7:

        for x, y in [
            (8, 10),
            (22, 19),
            (12, 26)
        ]:

            draw.line(
                (x, y, x, y + 4),
                fill=DARK_GRASS
            )

            draw.ellipse(
                (x - 2, y - 2, x + 2, y + 2),
                fill=(250, 190, 80)
            )

    # Fence
    elif tile_id == 8:

        draw.rectangle(
            (0, 8, 31, 12),
            fill=(175, 125, 75)
        )

        draw.rectangle(
            (0, 21, 31, 25),
            fill=(175, 125, 75)
        )

        draw.rectangle(
            (3, 3, 8, 30),
            fill=BROWN
        )

        draw.rectangle(
            (24, 3, 29, 30),
            fill=BROWN
        )

    # Bush
    elif tile_id == 9:

        draw.ellipse(
            (3, 9, 29, 29),
            fill=DARK_GRASS
        )

        draw.ellipse(
            (7, 7, 22, 22),
            fill=LIGHT_GRASS
        )

    return image


# ==========================================
# TILESET GENERATOR
# ==========================================

def create_tileset(grass=GRASS):

    columns = 8
    rows = 3

    tileset, _ = canvas(
        columns * TILE_SIZE,
        rows * TILE_SIZE
    )

    # Tiles 0-9
    for tile_id in range(10):

        tile = create_tile(
            tile_id,
            grass
        )

        column = tile_id % columns
        row = tile_id // columns

        tileset.paste(
            tile,
            (
                column * TILE_SIZE,
                row * TILE_SIZE
            )
        )

    # Farmhouse image
    farmhouse = create_building()

    ground = Image.new(
        "RGBA",
        (96, 96),
        grass
    )

    ground.alpha_composite(farmhouse)

    # Farmhouse tiles 10-18
    for index in range(9):

        tile_id = 10 + index

        source_x = (
            index % 3
        ) * TILE_SIZE

        source_y = (
            index // 3
        ) * TILE_SIZE

        tile = ground.crop(
            (
                source_x,
                source_y,
                source_x + TILE_SIZE,
                source_y + TILE_SIZE
            )
        )

        destination_x = (
            tile_id % columns
        ) * TILE_SIZE

        destination_y = (
            tile_id // columns
        ) * TILE_SIZE

        tileset.paste(
            tile,
            (
                destination_x,
                destination_y
            )
        )

    return tileset


# ==========================================
# ENVIRONMENT TILESETS
# ==========================================

TILESETS = {
    "farm": GRASS,
    "village": (150, 172, 100),
    "forest": (75, 130, 70),
    "beach": (218, 198, 145),
    "mine": (105, 105, 110),
    "interior": (170, 135, 95)
}

for name, color in TILESETS.items():

    save_image(
        f"tilesets/{name}_tileset.png",
        create_tileset(color)
    )


# ==========================================
# SEASONAL TILESETS
# ==========================================

SEASON_COLORS = {
    "spring": (120, 170, 85),
    "summer": (95, 160, 65),
    "autumn": (175, 155, 75),
    "winter": (220, 230, 235)
}

for season, color in SEASON_COLORS.items():

    save_image(
        f"tilesets/seasons/{season}.png",
        create_tileset(color)
    )


# ==========================================
# CROP CONFIGURATION
# ==========================================

CROPS = {
    "carrot": (235, 135, 45),
    "potato": (185, 145, 90),
    "tomato": (220, 60, 50),
    "strawberry": (210, 50, 75),
    "corn": (245, 205, 65),
    "pumpkin": (230, 130, 40),
    "cabbage": (115, 190, 85),
    "wheat": (220, 180, 85),
    "sunflower": (250, 215, 60)
}

CROP_STAGES = [
    "seed",
    "sprout",
    "growing",
    "mature"
]


# ==========================================
# CROP SPRITE GENERATOR
# ==========================================

def create_crop(name, color, stage):

    image, draw = canvas()

    # Seed stage
    if stage == 0:

        draw.ellipse(
            (12, 19, 19, 23),
            fill=(220, 185, 120),
            outline=BROWN
        )

    else:

        # Stem
        draw.line(
            (16, 28, 16, 22 - stage * 5),
            fill=DARK_GRASS,
            width=2
        )

        # Leaves
        for index in range(stage):

            y = 21 - index * 5

            draw.ellipse(
                (7, y - 4, 16, y + 2),
                fill=LIGHT_GRASS
            )

            draw.ellipse(
                (16, y - 6, 25, y),
                fill=DARK_GRASS
            )

        # Mature produce
        if stage == 3:

            if name == "carrot":

                draw.polygon(
                    [
                        (10, 17),
                        (22, 17),
                        (16, 30)
                    ],
                    fill=color,
                    outline=BROWN
                )

            elif name == "tomato":

                for x, y in [
                    (10, 21),
                    (22, 21),
                    (16, 26)
                ]:

                    draw.ellipse(
                        (x - 5, y - 5, x + 5, y + 5),
                        fill=color,
                        outline=BROWN
                    )

            elif name == "corn":

                draw.ellipse(
                    (12, 8, 21, 27),
                    fill=color,
                    outline=BROWN
                )

            elif name == "sunflower":

                draw.ellipse(
                    (5, 1, 27, 23),
                    fill=color,
                    outline=BROWN
                )

                draw.ellipse(
                    (11, 7, 21, 17),
                    fill=BROWN
                )

            else:

                draw.ellipse(
                    (8, 15, 24, 28),
                    fill=color,
                    outline=BROWN
                )

    return image


# ==========================================
# GENERATE ALL CROP STAGES
# ==========================================

for name, color in CROPS.items():

    for stage in range(4):

        image = create_crop(
            name,
            color,
            stage
        )

        filename = CROP_STAGES[stage]

        save_image(
            f"crops/{name}/{filename}.png",
            image
        )


# ==========================================
# SEED PACKET GENERATOR
# ==========================================

def create_seed_packet(color):

    image, draw = canvas()

    draw.rectangle(
        (7, 5, 25, 28),
        fill=CREAM,
        outline=BROWN
    )

    draw.rectangle(
        (7, 5, 25, 9),
        fill=color
    )

    draw.ellipse(
        (12, 14, 20, 21),
        fill=color
    )

    return image


# ==========================================
# GENERATE SEED PACKETS AND PRODUCE
# ==========================================

for name, color in CROPS.items():

    save_image(
        f"items/seeds/{name}_seed.png",
        create_seed_packet(color)
    )

    folder = (
        "fruits"
        if name == "strawberry"
        else "vegetables"
    )

    image = create_crop(
        name,
        color,
        3
    )

    save_image(
        f"items/{folder}/{name}.png",
        image
    )


# ==========================================
# FARM ANIMAL CONFIGURATION
# ==========================================

ANIMALS = {
    "chicken": (245, 240, 220),
    "cow": (235, 230, 210),
    "sheep": (245, 245, 235),
    "pig": (235, 155, 165),
    "duck": (235, 220, 120),
    "horse": (145, 95, 65),
    "dog": (175, 125, 80),
    "cat": (155, 155, 165)
}


# ==========================================
# ANIMAL SPRITE GENERATOR
# ==========================================

def create_animal(name, color):

    image, draw = canvas()

    # Body
    draw.ellipse(
        (4, 12, 25, 26),
        fill=color,
        outline=BROWN
    )

    # Head
    draw.ellipse(
        (19, 7, 30, 20),
        fill=color,
        outline=BROWN
    )

    # Eye
    draw.point(
        (26, 12),
        fill=BROWN
    )

    # Legs
    for x in (7, 19):

        draw.rectangle(
            (x, 24, x + 3, 29),
            fill=BROWN
        )

    # Bird beak
    if name in ("chicken", "duck"):

        draw.polygon(
            [
                (28, 13),
                (31, 15),
                (28, 17)
            ],
            fill=(245, 170, 50)
        )

    # Animal ears
    elif name in ("cat", "dog", "horse"):

        draw.polygon(
            [
                (19, 11),
                (20, 2),
                (25, 10)
            ],
            fill=color,
            outline=BROWN
        )

    # Cow spots
    if name == "cow":

        draw.ellipse(
            (7, 14, 13, 21),
            fill=BROWN
        )

    # Pig snout
    if name == "pig":

        draw.ellipse(
            (24, 13, 31, 19),
            fill=(210, 115, 135),
            outline=BROWN
        )

    # Chicken comb
    if name == "chicken":

        draw.rectangle(
            (22, 4, 25, 8),
            fill=(210, 50, 45)
        )

    return image


# ==========================================
# GENERATE FARM ANIMALS
# ==========================================

for name, color in ANIMALS.items():

    save_image(
        f"animals/{name}.png",
        create_animal(name, color)
    )


# ==========================================
# TOOL GENERATOR
# ==========================================

def create_tool(name):

    image, draw = canvas()

    if name == "watering_can":

        draw.rectangle(
            (11, 12, 27, 27),
            fill=(100, 155, 180),
            outline=BROWN
        )

        draw.arc(
            (14, 4, 24, 16),
            180,
            360,
            fill=METAL,
            width=3
        )

        draw.line(
            (12, 22, 3, 9),
            fill=METAL,
            width=4
        )

    else:

        # Wooden handle
        draw.line(
            (6, 28, 23, 8),
            fill=BROWN,
            width=4
        )

        # Hoe blade
        if name == "hoe":

            draw.line(
                (15, 4, 29, 14),
                fill=METAL,
                width=4
            )

        # Axe blade
        elif name == "axe":

            draw.polygon(
                [
                    (19, 5),
                    (29, 8),
                    (26, 17),
                    (17, 12)
                ],
                fill=METAL,
                outline=BROWN
            )

        # Pickaxe head
        elif name == "pickaxe":

            draw.line(
                (12, 7, 22, 4, 30, 13),
                fill=METAL,
                width=4
            )

        # Fishing rod
        elif name == "fishing_rod":

            draw.line(
                (23, 8, 29, 24),
                fill=METAL
            )

            draw.point(
                (29, 25),
                fill=(220, 60, 40)
            )

        # Sickle blade
        elif name == "sickle":

            draw.arc(
                (12, 2, 30, 20),
                180,
                330,
                fill=METAL,
                width=4
            )

    return image


TOOLS = [
    "hoe",
    "watering_can",
    "axe",
    "pickaxe",
    "fishing_rod",
    "sickle"
]

for name in TOOLS:

    save_image(
        f"items/tools/{name}.png",
        create_tool(name)
    )


# ==========================================
# INVENTORY ITEM CONFIGURATION
# ==========================================

ITEMS = {

    "fish": [
        "carp",
        "trout",
        "salmon"
    ],

    "minerals": [
        "copper",
        "iron",
        "gold",
        "quartz"
    ],

    "materials": [
        "wood",
        "stone",
        "fiber"
    ],

    "animal_products": [
        "egg",
        "milk",
        "wool"
    ],

    "food": [
        "bread",
        "soup",
        "salad"
    ],

    "gifts": [
        "bouquet",
        "gift_box"
    ]
}


# ==========================================
# INVENTORY ITEM SPRITES
# ==========================================

def create_item(folder, name, color):

    image, draw = canvas()

    if folder == "fish":

        draw.ellipse(
            (5, 9, 25, 23),
            fill=color,
            outline=BROWN
        )

        draw.polygon(
            [
                (22, 16),
                (31, 7),
                (31, 25)
            ],
            fill=color,
            outline=BROWN
        )

        draw.point(
            (10, 14),
            fill=BROWN
        )

    elif name == "wood":

        draw.rectangle(
            (5, 10, 25, 25),
            fill=BROWN
        )

        draw.ellipse(
            (19, 10, 29, 25),
            fill=(190, 140, 85),
            outline=BROWN
        )

    elif name == "egg":

        draw.ellipse(
            (8, 4, 24, 29),
            fill=(250, 240, 215),
            outline=BROWN
        )

    elif name == "milk":

        draw.rectangle(
            (9, 9, 23, 29),
            fill=CREAM,
            outline=BROWN
        )

        draw.rectangle(
            (12, 3, 20, 9),
            fill=METAL
        )

    elif name == "gift_box":

        draw.rectangle(
            (5, 8, 27, 28),
            fill=(200, 90, 90),
            outline=BROWN
        )

        draw.rectangle(
            (14, 8, 18, 28),
            fill=(245, 200, 75)
        )

        draw.rectangle(
            (5, 15, 27, 19),
            fill=(245, 200, 75)
        )

    else:

        draw.polygon(
            [
                (6, 25),
                (4, 13),
                (15, 5),
                (25, 9),
                (29, 23),
                (20, 28)
            ],
            fill=color,
            outline=BROWN
        )

        draw.line(
            (8, 13, 15, 8, 22, 11),
            fill=CREAM,
            width=2
        )

    return image


ITEM_COLORS = [
    (180, 130, 75),
    (150, 160, 170),
    (220, 190, 75),
    (170, 130, 205)
]

for folder, names in ITEMS.items():

    for index, name in enumerate(names):

        color = ITEM_COLORS[
            index % len(ITEM_COLORS)
        ]

        image = create_item(
            folder,
            name,
            color
        )

        save_image(
            f"items/{folder}/{name}.png",
            image
        )


# ==========================================
# DECORATION GENERATOR
# ==========================================

DECORATIONS = [
    ("furniture", "chair"),
    ("fences", "wood_fence"),
    ("flowers", "wildflower"),
    ("lamps", "lamp"),
    ("paths", "dirt_path")
]

for folder, name in DECORATIONS:

    if folder == "fences":

        image = create_tile(8)

    elif folder == "flowers":

        image = create_tile(7)

    elif folder == "paths":

        image = create_tile(2)

    else:

        image, draw = canvas()

        if name == "chair":

            draw.rectangle(
                (9, 5, 23, 18),
                fill=BROWN
            )

            draw.rectangle(
                (7, 17, 25, 22),
                fill=(175, 125, 75)
            )

            draw.rectangle(
                (9, 22, 12, 30),
                fill=BROWN
            )

            draw.rectangle(
                (20, 22, 23, 30),
                fill=BROWN
            )

        elif name == "lamp":

            draw.rectangle(
                (14, 12, 18, 29),
                fill=BROWN
            )

            draw.rectangle(
                (8, 5, 24, 15),
                fill=(240, 205, 100),
                outline=BROWN
            )

    save_image(
        f"decorations/{folder}/{name}.png",
        image
    )


# ==========================================
# WEATHER AND PARTICLE EFFECTS
# ==========================================

EFFECTS = {
    "rain": (100, 180, 240, 180),
    "snow": (250, 250, 255, 230),
    "dust": (185, 150, 100, 140),
    "splash": (120, 190, 240, 200),
    "sparkle": (255, 225, 90, 240),
    "particles": (230, 210, 150, 200)
}

for name, color in EFFECTS.items():

    image, draw = canvas()

    rng = random.Random(31)

    for _ in range(12):

        x = rng.randrange(3, 29)
        y = rng.randrange(3, 27)

        if name == "rain":

            draw.line(
                (x, y, x - 2, y + 5),
                fill=color
            )

        elif name == "sparkle":

            draw.line(
                (x - 2, y, x + 2, y),
                fill=color
            )

            draw.line(
                (x, y - 2, x, y + 2),
                fill=color
            )

        else:

            draw.ellipse(
                (x, y, x + 2, y + 2),
                fill=color
            )

    save_image(
        f"effects/{name}.png",
        image
    )


# ==========================================
# USER INTERFACE ASSETS
# ==========================================

UI_ASSETS = [

    ("buttons", "normal", (280, 55)),
    ("buttons", "hover", (280, 55)),

    ("panels", "panel", (192, 128)),

    ("icons", "gold", (32, 32)),

    ("inventory", "slot", (64, 64)),
    ("toolbar", "slot", (64, 64)),

    ("dialogue", "box", (480, 120)),

    ("hearts", "heart", (32, 32)),

    ("cursors", "target", (32, 32))
]

for folder, name, size in UI_ASSETS:

    width, height = size

    image, draw = canvas(width, height)

    color = (
        (255, 220, 100)
        if name == "hover"
        else (225, 200, 155)
    )

    draw.rounded_rectangle(
        (1, 1, width - 2, height - 2),
        radius=5,
        fill=color,
        outline=BROWN,
        width=2
    )

    # Heart icon
    if name == "heart":

        image, draw = canvas()

        draw.polygon(
            [
                (5, 10),
                (11, 5),
                (16, 10),
                (22, 5),
                (28, 10),
                (28, 17),
                (16, 28),
                (5, 17)
            ],
            fill=(210, 65, 65)
        )

    # Gold coin
    elif name == "gold":

        image, draw = canvas()

        draw.ellipse(
            (7, 7, 25, 25),
            fill=(255, 215, 0),
            outline=BROWN
        )

    # Tile selection cursor
    elif name == "target":

        image, draw = canvas()

        draw.rectangle(
            (1, 1, 30, 30),
            outline=(255, 235, 130),
            width=2
        )

    save_image(
        f"ui/{folder}/{name}.png",
        image
    )


# ==========================================
# HEALTH AND ENERGY BARS
# ==========================================

BARS = {
    "energy_bar": (80, 155, 65),
    "health_bar": (210, 65, 65)
}

for name, color in BARS.items():

    image, draw = canvas(230, 15)

    draw.rounded_rectangle(
        (0, 0, 229, 14),
        radius=4,
        fill=color,
        outline=BROWN
    )

    save_image(
        f"ui/{name}.png",
        image
    )


# ==========================================
# GAME LOGO
# ==========================================

image, draw = canvas(480, 80)

font = ImageFont.load_default(size=30)

draw.text(
    (20, 20),
    "LITTLE MEADOW FARM",
    font=font,
    fill=CREAM,
    stroke_width=1,
    stroke_fill=BROWN
)

save_image(
    "ui/game_logo.png",
    image
)


# ==========================================
# BACKGROUND GENERATOR
# ==========================================

def create_background():

    image, draw = canvas(
        SCREEN_WIDTH,
        SCREEN_HEIGHT,
        (170, 215, 235)
    )

    # Sun
    draw.ellipse(
        (700, 30, 810, 140),
        fill=(255, 225, 130)
    )

    # Clouds
    for x, y in [
        (100, 70),
        (360, 100),
        (620, 45)
    ]:

        draw.ellipse(
            (x, y, x + 95, y + 45),
            fill=CREAM
        )

    # Hills
    draw.ellipse(
        (-200, 180, 650, 750),
        fill=DARK_GRASS
    )

    draw.ellipse(
        (400, 160, 1200, 800),
        fill=LIGHT_GRASS
    )

    # Foreground
    draw.rectangle(
        (0, 360, 960, 640),
        fill=GRASS
    )

    # Farmhouse
    farmhouse = create_building()

    farmhouse = farmhouse.resize(
        (240, 240),
        Image.Resampling.NEAREST
    )

    image.alpha_composite(
        farmhouse,
        (60, 220)
    )

    return image


# ==========================================
# GENERATE GAME BACKGROUNDS
# ==========================================

BACKGROUNDS = [
    "main_menu",
    "loading_screen",
    "character_creation"
]

for name in BACKGROUNDS:

    save_image(
        f"backgrounds/{name}.png",
        create_background()
    )


# ==========================================
# MUSIC GENERATOR
# ==========================================

def create_tone(frequency, duration):

    time = (
        np.arange(
            int(SAMPLE_RATE * duration)
        ) / SAMPLE_RATE
    )

    attack = np.minimum(
        1,
        time / 0.015
    )

    release = np.minimum(
        1,
        (duration - time) / 0.08
    )

    envelope = np.clip(
        attack * release,
        0,
        1
    )

    audio = (
        0.7 * np.sin(
            2 * np.pi * frequency * time
        )

        + 0.2 * np.sin(
            4 * np.pi * frequency * time
        )
    )

    return audio * envelope


def midi_to_frequency(note):

    return 440 * 2 ** (
        (note - 69) / 12
    )


# ==========================================
# ORIGINAL MELODY
# ==========================================

MELODY = [
    60, 64, 67, 69,
    67, 64, 62, 60,
    65, 69, 72, 69,
    67, 64, 62, 60
]


# ==========================================
# MUSIC CONFIGURATION
# ==========================================

MUSIC = {

    "main_menu": (0, 0.48),

    "spring": (2, 0.45),

    "summer": (5, 0.37),

    "autumn": (-3, 0.55),

    "winter": (-5, 0.65),

    "village": (7, 0.42),

    "forest": (0, 0.58),

    "mine": (-7, 0.70),

    "nighttime": (-2, 0.65)
}


# ==========================================
# GENERATE MUSIC TRACKS
# ==========================================

for name, configuration in MUSIC.items():

    shift, duration = configuration

    notes = []

    for note in MELODY:

        frequency = midi_to_frequency(
            note + shift
        )

        notes.append(
            create_tone(
                frequency,
                duration
            )
        )

    audio = np.concatenate(notes)

    # Reduce volume
    audio = audio * 0.17

    save_asset(
        f"music/{name}.ogg",

        lambda path: sf.write(
            str(path),
            audio,
            SAMPLE_RATE,
            format="OGG",
            subtype="VORBIS"
        )
    )


# ==========================================
# SOUND EFFECT CONFIGURATION
# ==========================================

SOUNDS = [

    "footsteps",
    "hoe",
    "watering",
    "chopping",
    "mining",
    "planting",
    "harvesting",
    "fishing",
    "purchase",
    "button_click",
    "level_up",
    "rain",

    "animals/chicken",
    "animals/cow",
    "animals/sheep",
    "animals/pig",
    "animals/duck",
    "animals/horse",
    "animals/dog",
    "animals/cat"
]


# ==========================================
# SOUND EFFECT GENERATOR
# ==========================================

for index, name in enumerate(SOUNDS):

    if name == "rain":

        duration = 1.5

    else:

        duration = (
            0.22 + (index % 3) * 0.08
        )

    time = (
        np.arange(
            int(SAMPLE_RATE * duration)
        ) / SAMPLE_RATE
    )

    rng = np.random.default_rng(index)

    if name == "rain":

        envelope = (
            np.ones_like(time) * 0.35
        )

    else:

        envelope = np.exp(-time * 8)

    frequency = 180 + index * 38

    tone = np.sin(
        2 * np.pi * frequency * time
    )

    noise = rng.uniform(
        -1,
        1,
        len(time)
    )

    audio = (
        0.45 * tone
        + 0.35 * noise
    )

    audio = (
        audio * envelope * 0.3
    )

    save_asset(
        f"sounds/{name}.wav",

        lambda path: sf.write(
            str(path),
            audio,
            SAMPLE_RATE,
            subtype="PCM_16"
        )
    )


# ==========================================
# FONT DIRECTORY
# ==========================================

save_asset(
    "fonts/README.txt",

    lambda path: path.write_text(
        "Use Pygame default fonts until licensed "
        "pixel-art fonts are added.\n",
        encoding="utf-8"
    )
)


# ==========================================
# GENERATION SUMMARY
# ==========================================

print("\n" + "=" * 50)

print("LITTLE MEADOW FARM")

print("ASSET GENERATION COMPLETE")

print("=" * 50)

print(f"Created: {CREATED}")

print(f"Preserved: {PRESERVED}")

print(f"Assets folder: {ASSETS_DIR}")

print("=" * 50)
