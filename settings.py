
from pathlib import Path


# ==========================================
# GAME INFORMATION
# ==========================================

GAME_TITLE = "Little Meadow Farm"
GAME_VERSION = "0.1.0"


# ==========================================
# SCREEN SETTINGS
# ==========================================

SCREEN_WIDTH = 960
SCREEN_HEIGHT = 640

FPS = 60

TILE_SIZE = 32
HUD_HEIGHT = 60


# ==========================================
# PROJECT DIRECTORIES
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

ASSETS_DIR = BASE_DIR / "assets"
CHARACTERS_DIR = ASSETS_DIR / "characters"
TILESETS_DIR = ASSETS_DIR / "tilesets"

MAPS_DIR = BASE_DIR / "maps"
DATA_DIR = BASE_DIR / "data"
SAVES_DIR = BASE_DIR / "saves"


# ==========================================
# GENERAL COLOURS
# ==========================================

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

CREAM = (255, 245, 220)
BROWN = (100, 65, 40)
GOLD = (255, 215, 0)

GRASS = (120, 170, 85)
DARK_GRASS = (90, 140, 65)
LIGHT_GRASS = (145, 190, 100)

SOIL = (139, 95, 60)
WATER = (70, 150, 210)


# ==========================================
# MAIN MENU SETTINGS
# ==========================================

MENU_BACKGROUND = (125, 180, 110)

BUTTON_WIDTH = 280
BUTTON_HEIGHT = 55
BUTTON_SPACING = 15

BUTTON_COLOR = (139, 95, 60)
BUTTON_HOVER_COLOR = (175, 125, 75)
BUTTON_BORDER_COLOR = (90, 55, 30)
BUTTON_TEXT_COLOR = (255, 245, 220)
BUTTON_DISABLED_COLOR = (115, 110, 100)

TITLE_COLOR = (255, 245, 220)
TITLE_SHADOW_COLOR = (80, 55, 35)

SKY_COLOR = (170, 215, 235)
CLOUD_COLOR = (255, 250, 240)
HILL_COLOR = (100, 155, 85)


# ==========================================
# PLAYER SETTINGS
# ==========================================

PLAYER_SPEED = 180

PLAYER_WIDTH = 32
PLAYER_HEIGHT = 48

PLAYER_START_X = 480
PLAYER_START_Y = 200

PLAYER_MAX_ENERGY = 100
PLAYER_MAX_HEALTH = 100

PLAYER_SHIRT_COLOR = (75, 130, 180)
PLAYER_TROUSERS_COLOR = (65, 70, 110)
PLAYER_SKIN_COLOR = (245, 200, 155)
PLAYER_HAIR_COLOR = (95, 60, 35)
PLAYER_HAT_COLOR = (220, 180, 100)
PLAYER_SHOE_COLOR = (75, 50, 35)
PLAYER_SHADOW_COLOR = (85, 120, 65)


# ==========================================
# STARTING PLAYER RESOURCES
# ==========================================

STARTING_MONEY = 100
STARTING_SEEDS = 10

STARTING_DAY = 1
STARTING_HOUR = 6
STARTING_MINUTE = 0


# ==========================================
# CALENDAR AND SEASONS
# ==========================================

DAYS_PER_SEASON = 28

SEASONS = [
    "Spring",
    "Summer",
    "Autumn",
    "Winter"
]


# ==========================================
# SPRITE AND ANIMATION SETTINGS
# ==========================================

PLAYER_SPRITE_PATH = CHARACTERS_DIR / "farmer.png"

SPRITE_WIDTH = 16
SPRITE_HEIGHT = 24

SPRITE_COLUMNS = 4
SPRITE_ROWS = 4

ANIMATION_SPEED = 8

SPRITE_DIRECTIONS = [
    "down",
    "left",
    "right",
    "up"
]


# ==========================================
# FARM MAP SETTINGS
# ==========================================

FARM_MAP_PATH = MAPS_DIR / "farm.json"

FARM_TILESET_PATH = TILESETS_DIR / "farm_tileset.png"

MAP_COLUMNS = 60
MAP_ROWS = 40

TILESET_COLUMNS = 8


# ==========================================
# TILE IDENTIFICATION NUMBERS
# ==========================================

TILE_GRASS = 0
TILE_DARK_GRASS = 1
TILE_PATH = 2
TILE_SOIL = 3
TILE_WATER = 4
TILE_TREE = 5
TILE_ROCK = 6
TILE_FLOWERS = 7
TILE_FENCE = 8
TILE_BUSH = 9

HOUSE_TILE_START = 10

TOTAL_TILES = 19


# ==========================================
# WORLD SETTINGS
# ==========================================

WORLD_WIDTH = MAP_COLUMNS * TILE_SIZE
WORLD_HEIGHT = MAP_ROWS * TILE_SIZE

# Camera viewport
VIEWPORT_WIDTH = SCREEN_WIDTH
VIEWPORT_HEIGHT = SCREEN_HEIGHT - HUD_HEIGHT


# ==========================================
# COLLISION SETTINGS
# ==========================================

PLAYER_HITBOX_WIDTH = 22
PLAYER_HITBOX_HEIGHT = 14

# Tiles that block player movement
SOLID_TILES = {
    TILE_WATER,
    TILE_TREE,
    TILE_ROCK,
    TILE_FENCE,
    TILE_BUSH,
    *range(HOUSE_TILE_START, TOTAL_TILES)
}


# ==========================================
# DEBUG SETTINGS
# ==========================================

DEBUG_PLAYER_COLOR = (50, 150, 255)
DEBUG_COLLISION_COLOR = (255, 60, 60)
DEBUG_TILE_COLOR = (255, 215, 0)
