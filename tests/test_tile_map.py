
import unittest

from src.systems.tile_map import TileMap


class TestTileMap(unittest.TestCase):

    def setUp(self):

        self.map_data = {
            "name": "Test Farm",
            "width": 3,
            "height": 2,
            "tile_size": 32,
            "tiles": [
                [0, 1, 2],
                [3, 4, 5]
            ]
        }

    def test_valid_map(self):

        TileMap.validate_map(
            self.map_data
        )

    def test_missing_property(self):

        del self.map_data["width"]

        with self.assertRaises(ValueError):

            TileMap.validate_map(
                self.map_data
            )

    def test_invalid_width(self):

        self.map_data["width"] = 5

        with self.assertRaises(ValueError):

            TileMap.validate_map(
                self.map_data
            )

    def test_invalid_height(self):

        self.map_data["height"] = 4

        with self.assertRaises(ValueError):

            TileMap.validate_map(
                self.map_data
            )

    def test_negative_tile_id(self):

        self.map_data["tiles"][0][0] = -1

        with self.assertRaises(ValueError):

            TileMap.validate_map(
                self.map_data
            )

    def test_invalid_tile_size(self):

        self.map_data["tile_size"] = 0

        with self.assertRaises(ValueError):

            TileMap.validate_map(
                self.map_data
            )

    def test_world_to_tile(self):

        tile_map = TileMap.__new__(TileMap)
        tile_map.tile_size = 32

        result = tile_map.world_to_tile(
            64,
            96
        )

        self.assertEqual(
            result,
            (2, 3)
        )

    def test_get_tile(self):

        tile_map = TileMap.__new__(TileMap)

        tile_map.width = 3
        tile_map.height = 2
        tile_map.tiles = self.map_data["tiles"]

        self.assertEqual(
            tile_map.get_tile(1, 1),
            4
        )

    def test_out_of_bounds(self):

        tile_map = TileMap.__new__(TileMap)

        tile_map.width = 3
        tile_map.height = 2
        tile_map.tiles = self.map_data["tiles"]

        self.assertIsNone(
            tile_map.get_tile(10, 10)
        )


if __name__ == "__main__":

    unittest.main()
