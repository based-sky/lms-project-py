import arcade
import csv

from paddle import Paddle
from ball import Ball
from particle_system import create_particles
from game_over_view import GameOverView

SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 600
WIN_SCORE = 5


class GameView(arcade.View):

    def __init__(self):
        super().__init__()

        self.player1_score = 0
        self.player2_score = 0

        self.particles = arcade.SpriteList()

    def setup(self):

        self.player1 = Paddle(":resources:images/tiles/boxCrate_double.png", 0.2)
        self.player1.center_x = 50
        self.player1.center_y = 300

        self.player2 = Paddle(":resources:images/tiles/boxCrate_double.png", 0.2)
        self.player2.center_x = 950
        self.player2.center_y = 300

        self.ball = Ball(":resources:images/items/gemBlue.png", 0.2)
        self.ball.reset_ball()

    def on_show_view(self):
        self.setup()

    def on_draw(self):

        self.clear()

        self.player1.draw()
        self.player2.draw()
        self.ball.draw()
        self.particles.draw()

        arcade.draw_text(
            f"{self.player1_score} : {self.player2_score}",
            500,
            550,
            arcade.color.WHITE,
            30,
            anchor_x="center"
        )

    def on_update(self, delta_time):

        self.ball.update()
        self.player1.update()
        self.player2.update()
        self.particles.update()

        if arcade.check_for_collision(self.ball, self.player1):
            self.ball.change_x *= -1

        if arcade.check_for_collision(self.ball, self.player2):
            self.ball.change_x *= -1

        if self.ball.top > SCREEN_HEIGHT or self.ball.bottom < 0:
            self.ball.change_y *= -1

        if self.ball.left < 0:
            self.player2_score += 1
            self.ball.reset_ball()
            self.particles = create_particles(500, 300)

        if self.ball.right > SCREEN_WIDTH:
            self.player1_score += 1
            self.ball.reset_ball()
            self.particles = create_particles(500, 300)

        if self.player1_score >= WIN_SCORE:
            self.save_score("Player 1")
            self.window.show_view(GameOverView("Player 1"))

        if self.player2_score >= WIN_SCORE:
            self.save_score("Player 2")
            self.window.show_view(GameOverView("Player 2"))

    def save_score(self, winner):

        with open("data/scores.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([winner])

    def on_key_press(self, key, modifiers):

        if key == arcade.key.W:
            self.player1.change_y = 7

        if key == arcade.key.S:
            self.player1.change_y = -7

        if key == arcade.key.UP:
            self.player2.change_y = 7

        if key == arcade.key.DOWN:
            self.player2.change_y = -7

    def on_key_release(self, key, modifiers):

        if key in (arcade.key.W, arcade.key.S):
            self.player1.change_y = 0

        if key in (arcade.key.UP, arcade.key.DOWN):
            self.player2.change_y = 0