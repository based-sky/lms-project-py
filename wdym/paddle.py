import arcade

SCREEN_HEIGHT = 600


class Paddle(arcade.Sprite):

    def update(self):
        self.center_y += self.change_y

        if self.top > SCREEN_HEIGHT:
            self.top = SCREEN_HEIGHT

        if self.bottom < 0:
            self.bottom = 0