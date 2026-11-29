
import pygame


class CollisionSystem:

    @staticmethod
    def get_collisions(rect, obstacles):

        return [
            obstacle
            for obstacle in obstacles
            if rect.colliderect(obstacle)
        ]

    @staticmethod
    def resolve_horizontal(rect, obstacles, dx):

        collisions = CollisionSystem.get_collisions(
            rect,
            obstacles
        )

        for obstacle in collisions:

            if dx > 0:
                rect.right = min(
                    rect.right,
                    obstacle.left
                )

            elif dx < 0:
                rect.left = max(
                    rect.left,
                    obstacle.right
                )

        return rect

    @staticmethod
    def resolve_vertical(rect, obstacles, dy):

        collisions = CollisionSystem.get_collisions(
            rect,
            obstacles
        )

        for obstacle in collisions:

            if dy > 0:
                rect.bottom = min(
                    rect.bottom,
                    obstacle.top
                )

            elif dy < 0:
                rect.top = max(
                    rect.top,
                    obstacle.bottom
                )

        return rect

    @staticmethod
    def is_blocked(rect, obstacles):

        return any(
            rect.colliderect(obstacle)
            for obstacle in obstacles
        )
