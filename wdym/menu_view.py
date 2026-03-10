import arcade
from game_view import GameView


class MenuView(arcade.View):

    def on_draw(self):
        self.clear()

        arcade.draw_text(
            "PING PONG",
            500,
            400,
            arcade.color.WHITE,
            50,
            anchor_x="center"
        )

        arcade.draw_text(
            "Нажмите ENTER чтобы начать",
            500,
            300,
            arcade.color.GRAY,
            20,
            anchor_x="center"
        )

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ENTER:
            game = GameView()
            self.window.show_view(game)