import arcade
from menu_view import MenuView


class GameOverView(arcade.View):

    def __init__(self, winner):
        super().__init__()
        self.winner = winner

    def on_draw(self):
        self.clear()

        arcade.draw_text(
            f"Победил игрок {self.winner}",
            500,
            350,
            arcade.color.WHITE,
            40,
            anchor_x="center"
        )

        arcade.draw_text(
            "Нажмите ENTER для перезапуска",
            500,
            250,
            arcade.color.GRAY,
            20,
            anchor_x="center"
        )

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ENTER:
            menu = MenuView()
            self.window.show_view(menu)