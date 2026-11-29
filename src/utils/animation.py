
class Animation:

    def __init__(self, frames, speed=8):

        if not frames:
            raise ValueError(
                "Animation requires at least one frame"
            )

        if speed <= 0:
            raise ValueError(
                "Animation speed must be positive"
            )

        self.frames = frames
        self.speed = speed
        self.frame_index = 0.0

    def update(self, dt):

        self.frame_index += (
            self.speed * dt
        )

        self.frame_index %= len(
            self.frames
        )

    def get_current_frame(self):

        return self.frames[
            int(self.frame_index)
        ]

    def reset(self):

        self.frame_index = 0.0
