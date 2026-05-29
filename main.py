"""
Projet TP5 manu, arthur, SANTIAGO
"""
import arcade
import random

from game_state import GameState
from attack_animation import AttackType, AttackAnimation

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
        self.pts_player = 0
        self.pts_ordi = 0

        self.player_sprite = arcade.Sprite("assets/faceBeard.png", scale=0.6)
        self.player_sprite.position = (300, 600)

        self.computer_sprite = arcade.Sprite("assets/compy.png", scale=3)
        self.computer_sprite.position = (800, 600)

        self.scissor_sprite = AttackAnimation(AttackType.SCISSORS)
        self.scissor_sprite.scale = 0.6
        self.scissor_sprite.position = (450, 400)
        self.scissor_list = arcade.SpriteList()
        self.scissor_list.append(self.scissor_sprite)

        self.rock_sprite = AttackAnimation(AttackType.ROCK)
        self.scissor_sprite.scale = 0.8
        self.rock_sprite.position = (165, 415)
        self.rock_list = arcade.SpriteList()
        self.rock_list.append(self.rock_sprite)

        self.paper_sprite = AttackAnimation(AttackType.PAPER)
        self.paper_sprite.scale = 0.7
        self.paper_sprite.position = (310, 400)
        self.paper_list = arcade.SpriteList()
        self.paper_list.append(self.paper_sprite)

        self.players_list = arcade.SpriteList()
        self.players_list.append(self.player_sprite)
        self.players_list.append(self.computer_sprite)

        self.type_attaque_joueur = ""
        self.type_attaque_ordinateur = 0
        self.choisir_attaque = False
        self.background_color = arcade.color.BUD_GREEN

        # If you have sprite lists, you should create them here,
        # and set them to None

    def reset(self):
        """Reset the game to the initial state."""
        # Do changes needed to restart the game here if you want to support that
        pass

    def dessiner_player(self):
        self.players_list.draw()
        arcade.draw_rect_outline(arcade.rect.XYWH(150, 400, 100, 100), arcade.color.BLACK)
        arcade.draw_rect_outline(arcade.rect.XYWH(300, 400, 100, 100), arcade.color.BLACK)
        arcade.draw_rect_outline(arcade.rect.XYWH(450, 400, 100, 100), arcade.color.BLACK)

    def dessiner_ordi(self):
        self.players_list.draw()
        arcade.draw_rect_outline(arcade.rect.XYWH(800, 400, 100, 100), arcade.color.BLACK)


    def dessiner_titre(self):
        message = arcade.Text("Roche,Papier,Ciseaux", 225, 850, arcade.color.BLACK, font_size=50)
        message.draw()

    def dessiner_point_player(self):
        message = arcade.Text(f"votre pointage: {self.pts_player}", 25, 50, arcade.color.BLACK, font_size=23)
        message.draw()

    def dessiner_point_ordi(self):
        message = arcade.Text(f"pointage de l'ordinateur: {self.pts_ordi}", 625, 50, arcade.color.BLACK, font_size=23)
        message.draw()

    def dessiner_texte1(self):
        message = arcade.Text("appuyer sur espace pour commencer", 235, 800, arcade.color.BLACK, font_size=30)
        message.draw()

    def dessiner_texte2(self):
        message = arcade.Text("cliquer sur votre option", 235, 800, arcade.color.BLACK, font_size=30)
        message.draw()

    def dessiner_ordi_win(self):
        message = arcade.Text("l'ordi a gagné, appuyer sur espace pour rejouer", 235, 800, arcade.color.BLACK, font_size=30)
        message.draw()

    def dessiner_game_over_texte(self):
        message = arcade.Text(f"PARTIE FINIE, {self.winner} a gagné!", 235, 800, arcade.color.BLACK, font_size=40)
        message.draw()

    def dessiner_texte3(self):
        message = arcade.Text("appuyer sur espace pour rejouer", 250, 750, arcade.color.BLACK, font_size=30)
        message.draw()

    def on_draw(self):

        self.clear()
        self.dessiner_player()
        self.dessiner_ordi()
        self.dessiner_titre()
        self.dessiner_point_player()
        self.dessiner_point_ordi()

        if self.game_state == GameState.NOT_STARTED:
            self.dessiner_texte1()
            pass
        elif self.game_state == GameState.ROUND_ACTIVE:
            self.rock_sprite.position = (165, 415)
            self.rock_list.draw()
            self.scissor_sprite.position = (450, 400)
            self.scissor_list.draw()
            self.paper_sprite.position = (310, 400)
            self.paper_list.draw()
            self.dessiner_texte2()

        elif self.game_state == GameState.ROUND_DONE:
            if self.type_attaque_joueur == AttackType.SCISSORS:
                self.scissor_sprite.position = (450, 400)
                self.scissor_list.draw()
            elif self.type_attaque_joueur == AttackType.ROCK:
                self.rock_sprite.position = (165, 415)
                self.rock_list.draw()
            elif self.type_attaque_joueur == AttackType.PAPER:
                self.paper_sprite.position = (310, 400)
                self.paper_list.draw()

            if self.type_attaque_ordinateur == AttackType.ROCK:
                self.rock_sprite.position = (800, 400)
                self.rock_list.draw()
            elif self.type_attaque_ordinateur == AttackType.PAPER:
                self.paper_sprite.position = (800, 400)
                self.paper_list.draw()
            elif self.type_attaque_ordinateur == AttackType.SCISSORS:
                self.scissor_sprite.position = (800, 400)
                self.scissor_list.draw()


        if self.game_state == GameState.GAME_OVER:
            self.dessiner_game_over_texte()
            self.dessiner_texte3()
            self.pts_player = 0
            self.pts_ordi = 0


    def on_update(self, delta_time):
        """
        All the logic to move, and the game logic goes here.
        Normally, you'll call update() on the sprite lists that
        need it.
        """
        self.rock_sprite.on_update()
        self.paper_sprite.on_update()
        self.scissor_sprite.on_update()
        if self.choisir_attaque and self.game_state == GameState.ROUND_ACTIVE:

            ordi = random.randint(1, 3)

            if ordi == 1:
                self.type_attaque_ordinateur = AttackType.ROCK
                print('ORDI ROCK')
            elif ordi == 2:
                self.type_attaque_ordinateur = AttackType.PAPER
                print('ORDI PAPER')
            else:
                self.type_attaque_ordinateur = AttackType.SCISSORS
                print('ORDI SCISSORS')

            if self.type_attaque_joueur == self.type_attaque_ordinateur:
                print("NULLE")

            else:

                if self.type_attaque_ordinateur == AttackType.ROCK and self.type_attaque_joueur == AttackType.PAPER:
                    print("joueur gagne")
                    self.pts_player += 1
                    print(self.pts_player)

                elif self.type_attaque_ordinateur == AttackType.ROCK and self.type_attaque_joueur == AttackType.SCISSORS:
                    print("ordi gagne")
                    self.pts_ordi += 1
                    print(self.pts_ordi)

                elif self.type_attaque_ordinateur == AttackType.PAPER and self.type_attaque_joueur == AttackType.ROCK:
                    print("ordi gagne")
                    self.pts_ordi += 1
                    print(self.pts_ordi)

                elif self.type_attaque_ordinateur == AttackType.PAPER and self.type_attaque_joueur == AttackType.SCISSORS:
                    print("jouers gagne")
                    self.pts_player += 1
                    print(self.pts_player)

                elif self.type_attaque_ordinateur == AttackType.SCISSORS and self.type_attaque_joueur == AttackType.ROCK:
                    print("joueur gagne")
                    self.pts_player += 1
                    print(self.pts_player)

                elif self.type_attaque_ordinateur == AttackType.SCISSORS and self.type_attaque_joueur == AttackType.PAPER:
                    print("ordi gagne")
                    self.pts_ordi += 1
                    print(self.pts_ordi)
            self.game_state = GameState.ROUND_DONE

        if self.pts_ordi == 3:
            self.game_state = GameState.GAME_OVER
            self.winner = "ordi"

        if self.pts_player == 3:
            self.game_state = GameState.GAME_OVER
            self.winner = "player"


    def on_key_press(self, key, key_modifiers):
        if key == arcade.key.SPACE:
            if self.game_state == GameState.NOT_STARTED:
                self.game_state = GameState.ROUND_ACTIVE

            elif self.game_state == GameState.ROUND_DONE:
                self.game_state = GameState.ROUND_ACTIVE
                self.choisir_attaque = False
                self.type_attaque_ordinateur = None

            elif self.game_state == GameState.GAME_OVER:
                self.game_state = GameState.ROUND_ACTIVE

    def on_mouse_press(self, x, y, button, key_modifiers):
        """
        Called when the user presses a mouse button.
        """
        if self.game_state != GameState.ROUND_ACTIVE:
            return

        if self.rock_sprite.collides_with_point((x, y)):
            self.choisir_attaque = True
            print("rock!!!!")
            self.type_attaque_joueur = AttackType.ROCK

        if self.paper_sprite.collides_with_point((x, y)):
            self.choisir_attaque = True
            print("paper!!!!")
            self.type_attaque_joueur = AttackType.PAPER

        if self.scissor_sprite.collides_with_point((x, y)):
            self.choisir_attaque = True
            print("scissor!!!!")
            self.type_attaque_joueur = AttackType.SCISSORS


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
