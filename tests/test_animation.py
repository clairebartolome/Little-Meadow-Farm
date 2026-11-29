
import unittest

from src.utils.animation import Animation


class TestAnimation(unittest.TestCase):

    def setUp(self):

        self.frames = [
            "frame_0",
            "frame_1",
            "frame_2",
            "frame_3"
        ]

        self.animation = Animation(
            self.frames,
            speed=8
        )

    def test_initial_frame(self):

        self.assertEqual(
            self.animation.get_current_frame(),
            "frame_0"
        )

    def test_next_frame(self):

        self.animation.update(0.125)

        self.assertEqual(
            self.animation.get_current_frame(),
            "frame_1"
        )

    def test_animation_loop(self):

        self.animation.update(0.5)

        self.assertEqual(
            self.animation.get_current_frame(),
            "frame_0"
        )

    def test_animation_reset(self):

        self.animation.update(0.25)
        self.animation.reset()

        self.assertEqual(
            self.animation.get_current_frame(),
            "frame_0"
        )

    def test_empty_animation(self):

        with self.assertRaises(ValueError):
            Animation([], speed=8)

    def test_invalid_speed(self):

        with self.assertRaises(ValueError):
            Animation(self.frames, speed=0)


if __name__ == "__main__":

    unittest.main()
