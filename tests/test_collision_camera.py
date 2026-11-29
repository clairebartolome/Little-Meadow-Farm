
import unittest

import pygame

from src.systems.collision import CollisionSystem
from src.systems.camera import Camera


class TestCollision(unittest.TestCase):

    def setUp(self):

        self.obstacle = pygame.Rect(
            100, 100, 32, 32
        )

        self.obstacles = [
            self.obstacle
        ]

    def test_no_collision(self):

        player = pygame.Rect(
            20, 20, 22, 14
        )

        self.assertFalse(
            CollisionSystem.is_blocked(
                player,
                self.obstacles
            )
        )

    def test_collision(self):

        player = pygame.Rect(
            110, 110, 22, 14
        )

        self.assertTrue(
            CollisionSystem.is_blocked(
                player,
                self.obstacles
            )
        )

    def test_horizontal_right(self):

        player = pygame.Rect(
            90, 105, 22, 14
        )

        CollisionSystem.resolve_horizontal(
            player,
            self.obstacles,
            10
        )

        self.assertEqual(
            player.right,
            self.obstacle.left
        )

    def test_horizontal_left(self):

        player = pygame.Rect(
            125, 105, 22, 14
        )

        CollisionSystem.resolve_horizontal(
            player,
            self.obstacles,
            -10
        )

        self.assertEqual(
            player.left,
            self.obstacle.right
        )

    def test_vertical_down(self):

        player = pygame.Rect(
            105, 95, 22, 14
        )

        CollisionSystem.resolve_vertical(
            player,
            self.obstacles,
            10
        )

        self.assertEqual(
            player.bottom,
            self.obstacle.top
        )

    def test_vertical_up(self):

        player = pygame.Rect(
            105, 125, 22, 14
        )

        CollisionSystem.resolve_vertical(
            player,
            self.obstacles,
            -10
        )

        self.assertEqual(
            player.top,
            self.obstacle.bottom
        )


class TestCamera(unittest.TestCase):

    def setUp(self):

        self.camera = Camera(
            1920,
            1280,
            960,
            580,
            60
        )

    def test_top_left_boundary(self):

        target = pygame.Rect(
            0, 0, 32, 48
        )

        self.camera.update(target)

        self.assertEqual(
            self.camera.offset.x,
            0
        )

        self.assertEqual(
            self.camera.offset.y,
            0
        )

    def test_bottom_right_boundary(self):

        target = pygame.Rect(
            1888, 1232, 32, 48
        )

        self.camera.update(target)

        self.assertEqual(
            self.camera.offset.x,
            960
        )

        self.assertEqual(
            self.camera.offset.y,
            700
        )

    def test_camera_apply(self):

        self.camera.offset.update(
            100, 200
        )

        rect = pygame.Rect(
            150, 250, 32, 48
        )

        result = self.camera.apply(rect)

        self.assertEqual(
            result.topleft,
            (50, 110)
        )

    def test_coordinate_conversion(self):

        self.camera.offset.update(
            100, 200
        )

        screen_position = (
            self.camera.world_to_screen(
                150, 250
            )
        )

        world_position = (
            self.camera.screen_to_world(
                *screen_position
            )
        )

        self.assertEqual(
            world_position,
            (150, 250)
        )


if __name__ == "__main__":

    unittest.main()
