import arcade
import random

SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 600


class Ball(arcade.Sprite):

    def reset_ball(self):
        self.center_x = SCREEN_WIDTH // 2
        self.center_y = SCREEN_HEIGHT // 2

        self.change_x = random.choice([-5, 5])
        self.change_y = random.choice([-5, 5])