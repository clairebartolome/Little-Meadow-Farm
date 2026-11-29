
import pygame


class SpriteSheet:

    def __init__(self, path, frame_width,
                 frame_height):

        self.sheet = pygame.image.load(
            str(path)
        ).convert_alpha()

        self.frame_width = frame_width
        self.frame_height = frame_height

    def get_frame(self, column, row):

        # Calculate frame position
        frame_rect = pygame.Rect(
            column * self.frame_width,
            row * self.frame_height,
            self.frame_width,
            self.frame_height
        )

        # Create transparent surface
        frame = pygame.Surface(
            (
                self.frame_width,
                self.frame_height
            ),
            pygame.SRCALPHA
        )

        # Extract frame from sprite sheet
        frame.blit(
            self.sheet,
            (0, 0),
            frame_rect
        )

        return frame

    def get_animation(self, row,
                      frame_count, size=None):

        frames = []

        for column in range(frame_count):

            frame = self.get_frame(
                column,
                row
            )

            # Resize character sprite
            if size is not None:

                frame = pygame.transform.scale(
                    frame,
                    size
                )

            frames.append(frame)

        return frames
