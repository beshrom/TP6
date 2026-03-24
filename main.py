"""
Projet TP5 manu, arthur, SANTIAGO
"""
import arcade
import random

from game_state import GameState


SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 1000
WINDOW_TITLE = "roche, papier, ciseaux"


class GameView(arcade.View):
    """
    Main application class.

    NOTE: Go ahead and delete the methods you don't need.
    If you do need a method, delete the 'pass' and replace it
    with your own code. Don't leave 'pass' in this program.
    """

    def __init__(self):
        super().__init__()
        self.game_state = GameState.NOT_STARTED
        self.score_joueur = 0
        self.score_ordinateur = 0


        self.type_attaque_joueur = None
        self.type_attaque_ordinateur = None
        self.choisir_attaque = False


        self.background_color = arcade.color.WHITE

        # If you have sprite lists, you should create them here,
        # and set them to None

    def reset(self):
        """Reset the game to the initial state."""
        # Do changes needed to restart the game here if you want to support that
        pass

    def dessiner_player(self):
        arcade.draw_circle_filled(300, 500, 40, arcade.color.BLACK)
        arcade.draw_rect_outline(arcade.rect.XYWH(150, 400, 100, 100), arcade.color.BLACK)
        arcade.draw_rect_outline(arcade.rect.XYWH(300, 400, 100, 100), arcade.color.BLACK)
        arcade.draw_rect_outline(arcade.rect.XYWH(450, 400, 100, 100), arcade.color.BLACK)


    def dessiner_ordi(self):
        arcade.draw_rect_filled(arcade.rect.XYWH(800, 500, 75, 75), arcade.color.BLACK)
        arcade.draw_rect_outline(arcade.rect.XYWH(800, 400, 100, 100), arcade.color.BLACK)


    def dessiner_text(self):
        message = arcade.Text("Roche,Papier,Ciseaux", 225, 850, arcade.color.BLACK, font_size=50)
        message.draw()


    def on_draw(self):
        """
        Render the screen.
        """

        # This command should happen before we start drawing. It will clear
        # the screen to the background color, and erase what we drew last frame.
        self.clear()
        self.dessiner_player()
        self.dessiner_ordi()
        self.dessiner_text()

        # Call draw() on all your sprite lists below

    def on_update(self, delta_time):
        """
        All the logic to move, and the game logic goes here.
        Normally, you'll call update() on the sprite lists that
        need it.
        """
        pass

    def on_key_press(self, key, key_modifiers):
        """
        Called whenever a key on the keyboard is pressed.

        For a full list of keys, see:
        https://api.arcade.academy/en/latest/arcade.key.html
        """
        if key == arcade.key.SPACE:

            pass

    def on_mouse_press(self, x, y, button, key_modifiers):
        """
        Called when the user presses a mouse button.
        """
        pass



def main():
    """ Main function """
    # Create a window class. This is what actually shows up on screen
    window = arcade.Window(SCREEN_WIDTH, SCREEN_HEIGHT, WINDOW_TITLE)

    # Create and setup the GameView
    game = GameView()

    # Show GameView on screen
    window.show_view(game)

    # Start the arcade game loop
    arcade.run()



if __name__ == "__main__":
    main()




#
#

#
#

#
#
# def dessiner_point():
#
#     point += 1
#
#
# dessiner_text()
#
# dessiner_ordi()
#
# dessiner_player()
#
#
# arcade.finish_render()
# arcade.run()