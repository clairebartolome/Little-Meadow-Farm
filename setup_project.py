
from pathlib import Path
import json


# =============================================
# PROJECT CONFIGURATION
# =============================================

ROOT = Path(__file__).resolve().parent

created_files = []
created_folders = []
existing_files = []


# =============================================
# PROJECT DIRECTORIES
# =============================================

DIRECTORIES = [
    ".github/workflows",
    ".github/ISSUE_TEMPLATE",

    # Characters
    "assets/characters",
    "assets/characters/animations",
    "assets/characters/portraits",

    # NPCs
    "assets/npcs/shopkeeper",
    "assets/npcs/blacksmith",
    "assets/npcs/fisherman",
    "assets/npcs/carpenter",
    "assets/npcs/doctor",
    "assets/npcs/villagers",

    # Animals
    "assets/animals",

    # Crops
    "assets/crops/carrot",
    "assets/crops/potato",
    "assets/crops/tomato",
    "assets/crops/strawberry",
    "assets/crops/corn",
    "assets/crops/pumpkin",
    "assets/crops/cabbage",
    "assets/crops/wheat",
    "assets/crops/sunflower",

    # Buildings and maps
    "assets/buildings",
    "assets/tilesets",
    "assets/tilesets/seasons",

    # Items
    "assets/items/tools",
    "assets/items/seeds",
    "assets/items/vegetables",
    "assets/items/fruits",
    "assets/items/fish",
    "assets/items/minerals",
    "assets/items/materials",
    "assets/items/animal_products",
    "assets/items/food",
    "assets/items/gifts",

    # Decorations
    "assets/decorations/furniture",
    "assets/decorations/fences",
    "assets/decorations/flowers",
    "assets/decorations/lamps",
    "assets/decorations/paths",

    # Effects
    "assets/effects",

    # User interface
    "assets/ui/buttons",
    "assets/ui/panels",
    "assets/ui/icons",
    "assets/ui/cursors",
    "assets/ui/inventory",
    "assets/ui/toolbar",
    "assets/ui/dialogue",
    "assets/ui/hearts",

    # Other assets
    "assets/backgrounds",
    "assets/fonts",
    "assets/music",
    "assets/sounds",
    "assets/sounds/animals",

    # Game data
    "data",

    # Maps
    "maps",
    "maps/mines",
    "maps/interiors",

    # Source code
    "src",
    "src/core",
    "src/entities",
    "src/scenes",
    "src/systems",
    "src/ui",
    "src/utils",

    # Development
    "tests",
    "scripts",
    "docs",
    "docs/screenshots",

    # Generated content
    "saves",
    "saves/backups",
    "build",
    "dist",
    "logs"
]


# =============================================
# PYTHON SOURCE FILES
# =============================================

PYTHON_MODULES = {

    "src/core": [
        "__init__",
        "game",
        "scene_manager",
        "asset_manager",
        "input_manager",
        "event_manager",
        "audio_manager",
        "config_manager"
    ],

    "src/entities": [
        "__init__",
        "entity",
        "player",
        "crop",
        "npc",
        "animal",
        "item",
        "tool",
        "building",
        "tree",
        "rock",
        "fish",
        "particle"
    ],

    "src/scenes": [
        "__init__",
        "base_scene",
        "main_menu",
        "settings_menu",
        "character_creation",
        "loading_scene",
        "game_scene",
        "pause_menu",
        "shop_scene",
        "fishing_scene",
        "mining_scene",
        "crafting_scene",
        "cooking_scene",
        "save_menu",
        "load_menu",
        "credits_scene"
    ],

    "src/systems": [
        "__init__",
        "tile_map",
        "camera",
        "collision",
        "farming",
        "tools",
        "crop_system",
        "inventory",
        "item_system",
        "time_system",
        "calendar",
        "lighting",
        "energy_system",
        "sleep_system",
        "economy",
        "shop_system",
        "save_system",
        "world_system",
        "npc_system",
        "dialogue_system",
        "animal_system",
        "fishing_system",
        "mining_system",
        "crafting_system",
        "cooking_system",
        "season_system",
        "weather_system",
        "relationship_system",
        "quest_system",
        "festival_system",
        "achievement_system",
        "building_system",
        "particle_system"
    ],

    "src/ui": [
        "__init__",
        "button",
        "toolbar",
        "hud",
        "inventory_menu",
        "inventory_slot",
        "drag_and_drop",
        "tooltip",
        "dialogue_box",
        "shop_menu",
        "crafting_menu",
        "cooking_menu",
        "calendar_menu",
        "relationship_menu",
        "quest_menu",
        "achievement_menu",
        "notification",
        "progress_bar",
        "slider",
        "text_input",
        "transition"
    ],

    "src/utils": [
        "__init__",
        "animation",
        "sprite_sheet",
        "helpers",
        "constants",
        "math_utils",
        "pathfinding",
        "json_loader",
        "logger",
        "debug"
    ],

    "tests": [
        "__init__",
        "test_animation",
        "test_tile_map",
        "test_collision_camera",
        "test_farming",
        "test_crops",
        "test_inventory",
        "test_items",
        "test_time",
        "test_calendar",
        "test_energy",
        "test_economy",
        "test_shops",
        "test_save_system",
        "test_npcs",
        "test_dialogue",
        "test_animals",
        "test_fishing",
        "test_mining",
        "test_crafting",
        "test_cooking",
        "test_seasons",
        "test_weather",
        "test_relationships",
        "test_quests",
        "test_audio",
        "test_integration"
    ],

    "scripts": [
        "generate_crops",
        "generate_items",
        "generate_village",
        "generate_maps",
        "validate_assets",
        "validate_data",
        "build_game",
        "run_tests"
    ]
}


# =============================================
# JSON DATABASE FILES
# =============================================

JSON_FILES = [
    "data/crops.json",
    "data/items.json",
    "data/tools.json",
    "data/animals.json",
    "data/fish.json",
    "data/minerals.json",
    "data/buildings.json",
    "data/shops.json",
    "data/recipes.json",
    "data/crafting.json",
    "data/cooking.json",
    "data/npcs.json",
    "data/dialogue.json",
    "data/relationships.json",
    "data/quests.json",
    "data/festivals.json",
    "data/seasons.json",
    "data/weather.json",
    "data/achievements.json",
    "data/default_settings.json"
]


# =============================================
# MAP FILES
# =============================================

MAP_FILES = [
    "maps/farm.json",
    "maps/village.json",
    "maps/forest.json",
    "maps/beach.json",
    "maps/mountains.json",

    "maps/mines/floor_01.json",
    "maps/mines/floor_02.json",
    "maps/mines/floor_03.json",

    "maps/interiors/farmhouse.json",
    "maps/interiors/barn.json",
    "maps/interiors/chicken_coop.json",
    "maps/interiors/general_store.json",
    "maps/interiors/blacksmith.json",
    "maps/interiors/bakery.json",
    "maps/interiors/clinic.json"
]


# =============================================
# DOCUMENTATION FILES
# =============================================

DOCUMENTATION_FILES = [
    "README.md",
    "CHANGELOG.md",
    "CREDITS.md",

    "docs/game-design.md",
    "docs/development-roadmap.md",
    "docs/architecture.md",
    "docs/player-guide.md",
    "docs/controls.md",
    "docs/farming-guide.md",
    "docs/asset-guide.md",
    "docs/testing-guide.md",
    "docs/installation.md",
    "docs/contribution-guide.md",

    ".github/ISSUE_TEMPLATE/bug_report.md",
    ".github/ISSUE_TEMPLATE/feature_request.md",
    ".github/pull_request_template.md"
]


# =============================================
# CREATE DIRECTORY
# =============================================

def create_directory(relative_path):

    path = ROOT / relative_path

    if not path.exists():

        path.mkdir(
            parents=True,
            exist_ok=True
        )

        created_folders.append(relative_path)

        print(f"[FOLDER CREATED] {relative_path}")


# =============================================
# CREATE FILE SAFELY
# =============================================

def create_file(relative_path, content=""):

    path = ROOT / relative_path

    # Protect existing files
    if path.exists():

        existing_files.append(relative_path)

        print(f"[PRESERVED] {relative_path}")

        return

    path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    # Exclusive creation prevents overwriting
    with path.open("x", encoding="utf-8") as file:

        file.write(content)

    created_files.append(relative_path)

    print(f"[FILE CREATED] {relative_path}")


# =============================================
# CREATE PYTHON MODULES
# =============================================

def create_python_modules():

    create_file("src/__init__.py")

    for folder, modules in PYTHON_MODULES.items():

        for module in modules:

            relative_path = (
                f"{folder}/{module}.py"
            )

            if module == "__init__":

                content = ""

            else:

                title = module.replace(
                    "_", " "
                ).title()

                content = (
                    f'"""Little Meadow Farm: {title}."""\n\n'
                    "# TODO: Implement this module.\n"
                )

            create_file(
                relative_path,
                content
            )


# =============================================
# CREATE JSON DATABASES
# =============================================

def create_json_databases():

    for relative_path in JSON_FILES:

        content = json.dumps(
            {},
            indent=4
        )

        create_file(
            relative_path,
            content + "\n"
        )


# =============================================
# CREATE MAP PLACEHOLDERS
# =============================================

def create_map_files():

    for relative_path in MAP_FILES:

        name = (
            Path(relative_path)
            .stem
            .replace("_", " ")
            .title()
        )

        # A valid minimal map
        map_data = {
            "name": name,
            "width": 1,
            "height": 1,
            "tile_size": 32,
            "tiles": [[0]]
        }

        content = json.dumps(
            map_data,
            indent=4
        )

        create_file(
            relative_path,
            content + "\n"
        )


# =============================================
# CREATE DOCUMENTATION
# =============================================

def create_documentation():

    for relative_path in DOCUMENTATION_FILES:

        title = (
            Path(relative_path)
            .stem
            .replace("-", " ")
            .replace("_", " ")
            .title()
        )

        content = (
            f"# {title}\n\n"
            "Little Meadow Farm\n\n"
            "Documentation in development.\n"
        )

        create_file(
            relative_path,
            content
        )


# =============================================
# CREATE GIT CONFIGURATION
# =============================================

def create_git_files():

    gitignore = """# Python virtual environments
.venv/
venv/
env/

# Python cache
__pycache__/
*.pyc
*.pyo

# IDE settings
.idea/
.vscode/

# Saved games
saves/*
!saves/.gitkeep

# Build output
build/
dist/
*.egg-info/

# Logs
logs/
*.log

# Testing cache
.pytest_cache/
.coverage
htmlcov/

# Environment variables
.env

# Operating system files
.DS_Store
Thumbs.db
"""

    create_file(
        ".gitignore",
        gitignore
    )

    create_file(
        ".gitattributes",
        "* text=auto\n"
    )

    create_file(
        "saves/.gitkeep"
    )


# =============================================
# CREATE PROJECT CONFIGURATION
# =============================================

def create_project_configuration():

    create_file(
        "requirements.txt",
        "pygame-ce==2.5.8\n"
    )

    create_file(
        "requirements-dev.txt",
        "-r requirements.txt\n"
        "pytest\n"
        "ruff\n"
        "pyinstaller\n"
    )

    pyproject = """[project]
name = "little-meadow-farm"
version = "0.1.0"
description = "A peaceful countryside farming simulator"
requires-python = ">=3.11"
dependencies = [
    "pygame-ce==2.5.8"
]

[tool.pytest.ini_options]
testpaths = ["tests"]

[tool.ruff]
line-length = 88
"""

    create_file(
        "pyproject.toml",
        pyproject
    )


# =============================================
# PRESERVE EMPTY ASSET FOLDERS
# =============================================

def create_gitkeep_files():

    for relative_path in DIRECTORIES:

        if relative_path.startswith("assets/"):

            path = ROOT / relative_path

            if not any(path.iterdir()):

                create_file(
                    f"{relative_path}/.gitkeep"
                )


# =============================================
# GENERATE PROJECT TREE
# =============================================

def generate_tree():

    ignored = {
        ".git",
        ".venv",
        "venv",
        ".idea",
        "__pycache__",
        "build",
        "dist",
        "logs",
        ".pytest_cache"
    }

    lines = [ROOT.name + "/"]

    def walk(directory, prefix=""):

        entries = sorted(
            [
                entry
                for entry in directory.iterdir()
                if entry.name not in ignored
                and not entry.is_symlink()
            ],
            key=lambda entry: (
                not entry.is_dir(),
                entry.name.lower()
            )
        )

        for index, entry in enumerate(entries):

            last = index == len(entries) - 1

            connector = (
                "└── " if last else "├── "
            )

            name = entry.name

            if entry.is_dir():
                name += "/"

            lines.append(
                prefix + connector + name
            )

            if entry.is_dir():

                extension = (
                    "    " if last else "│   "
                )

                walk(
                    entry,
                    prefix + extension
                )

    walk(ROOT)

    return "\n".join(lines)


# =============================================
# DISPLAY SUMMARY
# =============================================

def display_summary():

    print("\n" + "=" * 55)

    print("LITTLE MEADOW FARM")
    print("PROJECT STRUCTURE GENERATED")

    print("=" * 55)

    print(
        f"Folders created: {len(created_folders)}"
    )

    print(
        f"Files created: {len(created_files)}"
    )

    print(
        f"Existing files preserved: {len(existing_files)}"
    )

    print("\nNo existing files were overwritten.")

    print("\nIMPORTANT:")

    print(
        "New Python modules are placeholders."
    )

    print(
        "Existing gameplay code has been preserved."
    )

    print(
        "Graphics and audio must be added separately."
    )

    print("=" * 55)


# =============================================
# MAIN GENERATOR
# =============================================

def main():

    print("=" * 55)
    print("LITTLE MEADOW FARM PROJECT GENERATOR")
    print("=" * 55)

    print(f"\nProject location: {ROOT}\n")

    for directory in DIRECTORIES:

        create_directory(directory)

    create_python_modules()

    create_json_databases()

    create_map_files()

    create_documentation()

    create_git_files()

    create_project_configuration()

    create_gitkeep_files()

    tree = generate_tree()

    print("\nPROJECT STRUCTURE:\n")

    print(tree)

    create_file(
        "docs/project-structure.txt",
        tree + "\n"
    )

    display_summary()


if __name__ == "__main__":

    main()
