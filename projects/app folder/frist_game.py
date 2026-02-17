from kivy.config import Config
# This removes the red debug circle on right-click
Config.set('input', 'mouse', 'mouse,disable_multitouch')

from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.label import Label
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.graphics import Rectangle, Color
import random

Window.size = (400, 700)


class Game(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.game_over = False
        self.score = 0

        # ---------- PLAYER ----------
        self.player_size = (50, 50)
        self.player_x = Window.width / 2 - self.player_size[0] / 2
        self.player_y = 100

        with self.canvas:
            # Player (red)
            Color(1, 0, 0, 1)
            self.player = Rectangle(
                pos=(self.player_x, self.player_y),
                size=self.player_size
            )

            # ---------- ENEMY ----------
            self.enemy_size = (50, 50)
            self.enemy_speed = 200  # pixels per second
            self.enemy_x = random.randint(
                0, int(Window.width - self.enemy_size[0])
            )
            self.enemy_y = Window.height

            # Enemy (blue)
            Color(0, 0, 1, 1)
            self.enemy = Rectangle(
                pos=(self.enemy_x, self.enemy_y),
                size=self.enemy_size
            )

        # ---------- SCORE LABEL ----------
        self.score_label = Label(
            text=f"Score: {self.score}",
            font_size=24,
            size_hint=(None, None),
            pos=(10, Window.height - 40)
        )
        self.add_widget(self.score_label)

        # ---------- GAME OVER LABEL ----------
        self.game_over_label = Label(
            text="",
            font_size=32,
            halign="center",
            valign="middle"
        )
        # center the label
        self.game_over_label.size_hint = (None, None)
        self.game_over_label.width = Window.width
        self.game_over_label.height = 100
        self.game_over_label.center_x = Window.width / 2
        self.game_over_label.center_y = Window.height / 2
        self.add_widget(self.game_over_label)

        Clock.schedule_interval(self.update, 1 / 60)

    def reset_game(self):
        """Reset everything after game over."""
        self.game_over = False
        self.score = 0
        self.score_label.text = f"Score: {self.score}"
        self.game_over_label.text = ""

        self.player_x = Window.width / 2 - self.player_size[0] / 2
        self.player_y = 100
        self.player.pos = (self.player_x, self.player_y)

        self.enemy_x = random.randint(
            0, int(Window.width - self.enemy_size[0])
        )
        self.enemy_y = Window.height
        self.enemy.pos = (self.enemy_x, self.enemy_y)

    def on_touch_down(self, touch):
        if self.game_over:
            # tap to restart
            self.reset_game()
            return

        # move player left-right
        self.player_x = touch.x - self.player_size[0] / 2

        # keep inside screen
        if self.player_x < 0:
            self.player_x = 0
        if self.player_x + self.player_size[0] > Window.width:
            self.player_x = Window.width - self.player_size[0]

        self.player.pos = (self.player_x, self.player_y)

    def check_collision(self):
        """Simple box collision between player and enemy."""
        return (
            self.player_x < self.enemy_x + self.enemy_size[0] and
            self.player_x + self.player_size[0] > self.enemy_x and
            self.player_y < self.enemy_y + self.enemy_size[1] and
            self.player_y + self.player_size[1] > self.enemy_y
        )

    def update(self, dt):
        if self.game_over:
            return

        # move enemy down
        self.enemy_y -= self.enemy_speed * dt
        self.enemy.pos = (self.enemy_x, self.enemy_y)

        # enemy went off screen -> respawn at top + increase score
        if self.enemy_y + self.enemy_size[1] < 0:
            self.enemy_y = Window.height
            self.enemy_x = random.randint(
                0, int(Window.width - self.enemy_size[0])
            )
            self.enemy.pos = (self.enemy_x, self.enemy_y)

            self.score += 1
            self.score_label.text = f"Score: {self.score}"

        # collision
        if self.check_collision():
            print("GAME OVER")
            self.game_over = True
            self.game_over_label.text = "GAME OVER\nTap to restart"


class MyGameApp(App):
    def build(self):
        return Game()


if __name__ == "__main__":
    MyGameApp().run()
