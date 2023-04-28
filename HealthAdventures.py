
"""
Platformer Game
"""
import arcade

# Constants
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 650
SCREEN_TITLE = "Platformer"

# Constants used to scale our sprites from their original size
CHARACTER_SCALING = 1
TILE_SCALING = 0.5
APPLE_SCALING = 0.1
BURGER_SCALING = 0.8

# Calorie values for the apple and the burger
APPLE_CALORIES = 95
BURGER_CALORIES = 500

# New stages
STAGES = [
    {
        "name": "Stage 1",
        "walls": [
            {"image": ":resources:images/tiles/grassMid.png", "position": (x, 32)}
            for x in range(0, 1250, 64)
        ],
        "apples": [
            {"position": (x, 50)} for x in range(100, 1250, 200)
        ],
        "burgers": [
            {"position": (x, 320)} for x in range(80, 1250, 256 * 3)
        ],
        "player_position": (64, 128),
    },
    {
        "name": "Stage 2",
        "walls": [
            {"image": ":resources:images/tiles/grassMid.png", "position": (x, 32)}
            for x in range(0, 1250, 64)
        ] + [
            {"image": ":resources:images/tiles/grassCenter.png", "position": (x, 96)}
            for x in range(0, 1250, 128)
        ],
        "apples": [
            {"position": (x, 50)} for x in range(100, 1250, 100)
        ],
        "burgers": [
            {"position": (x, 320)} for x in range(80, 1250, 256 * 2)
        ],
        "player_position": (64, 128),
    },
    {
        "name": "Stage 3",
        "walls": [
            {"image": ":resources:images/tiles/grassMid.png", "position": (x, 32)}
            for x in range(0, 1250, 64)
        ] + [
            {"image": ":resources:images/tiles/grassCenter.png", "position": (x, 96)}
            for x in range(0, 1250, 128)
        ] + [
            {"image": ":resources:images/tiles/grassCliffRight.png", "position": (x, 160)}
            for x in range(0, 1250, 256)
        ],
        "apples": [
            {"position": (x, 50)} for x in range(100, 1250, 75)
        ],
        "burgers": [
            {"position": (x, 320)} for x in range(80, 1250, 256)
        ],
        "player_position": (64, 128),
    },
]


# Movement speed of player, in pixels per frame
PLAYER_MOVEMENT_SPEED = 5
GRAVITY = 1
PLAYER_JUMP_SPEED = 20


class MyGame(arcade.Window):
    """
    Main application class.
    """

    def restart_game(self):
        self.game_over = False
        self.win = False  # Add this line to reset the win flag
        self.score = 0
        self.total_calories = 0
        self.setup()

    def __init__(self):

        # Call the parent class and set up the window
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)

        # Load background music
        self.background_music = arcade.Sound(
            "C:\\Users\\Jera\\Desktop\\EducativeGameAssets\\dragon-ball-z-dokkan-battle-agl-gamma-2-intro-ost-(320-kbps)-By-tuna.voicemod.net.mp3",
            streaming=True)
        self.background_music_player = None  # Add this line to initialize the player instance variable
        self.background_music.play(volume=0.1, loop=True)

        # Our Scene Object
        self.scene = None
        self.setup(stage_name=STAGES[0]["name"])  # Call setup with the first stage name

        self.game_over = False

        # Separate variable that holds the player sprite
        self.player_sprite = None

        # Our physics engine
        self.physics_engine = None

        # A Camera that can be used for scrolling the screen
        self.camera = None

        # A Camera that can be used to draw GUI elements
        self.gui_camera = None

        # Keep track of the score
        self.score = 0

        # Keep track of the total calories
        self.total_calories = 0

        self.win = False

        # Load sounds

        self.collect_apple_sound = arcade.load_sound("C:/Users/Jera/Desktop/EducativeGameAssets/apple_bite.ogg")
        self.collect_burger_sound = arcade.load_sound("C:\\Users\\Jera\\Desktop\\EducativeGameAssets\\crunch.1.ogg")
        self.jump_sound = arcade.load_sound(":resources:sounds/jump1.wav")

        arcade.set_background_color(arcade.csscolor.CORNFLOWER_BLUE)

    def setup(self, stage_name=None):
        """Set up the game here. Call this function to restart the game."""

        # Set up the Camera
        self.camera = arcade.Camera(self.width, self.height)

        # Initialize Scene
        self.scene = arcade.Scene()
        self.scene.name = stage_name  # Set the name attribute for the scene

        # The rest of the setup function...

        # Set up the player, specifically placing it at these coordinates.
        image_source = "C:/Users/Jera/Desktop/EducativeGameAssets/spr_walk_strip2_0.png"
        self.player_sprite = arcade.Sprite(image_source, CHARACTER_SCALING)
        self.player_sprite.center_x = 64
        self.player_sprite.center_y = 128
        self.scene.add_sprite("Player", self.player_sprite)

        # Create the ground
        # This shows using a loop to place multiple sprites horizontally
        for x in range(0, 1250, 64):
            wall = arcade.Sprite(":resources:images/tiles/grassMid.png", TILE_SCALING)
            wall.center_x = x
            wall.center_y = 32
            self.scene.add_sprite("Walls", wall)

        # Put some crates on the ground
        # This shows using a coordinate list to place sprites
        coordinate_list = [[512, 96], [256, 96], [768, 96]]

        for coordinate in coordinate_list:
            # Add a crate on the ground
            wall = arcade.Sprite(
                ":resources:images/tiles/boxCrate_double.png", TILE_SCALING
            )
            wall.position = coordinate
            self.scene.add_sprite("Walls", wall)

        GROUND_Y = 50  # Set the ground level y value
        APPLE_COUNT = 5  # Set the number of apples you want

        # Calculate the horizontal spacing between apples
        spacing = (1250 - 100) // (APPLE_COUNT - 1)

        # Place apples for our character to pick up
        for i in range(APPLE_COUNT):
            x = 100 + i * spacing
            y = GROUND_Y
            apple = arcade.Sprite("C:/Users/Jera/Desktop/EducativeGameAssets/apple.png", APPLE_SCALING)
            apple.position = (x, y)
            self.scene.add_sprite("Apple", apple)

            # Place some burgers for our character to pick up
            for x in range(80, 1250, 256 * 3):
                burger = arcade.Sprite("C:\\Users\\Jera\\Desktop\\EducativeGameAssets\\burger.png", BURGER_SCALING)
                burger.center_x = x
                burger.center_y = 320
                self.scene.add_sprite("Burger", burger)

        # Create the 'physics engine'
        self.physics_engine = arcade.PhysicsEnginePlatformer(
            self.player_sprite, gravity_constant=GRAVITY, walls=self.scene["Walls"]
        )

    def on_draw(self):
        """Render the screen."""

        # Clear the screen to the background color
        self.clear()



            # Activate our Camera
        self.camera.use()

        # Draw our Scene
        self.scene.draw()

        # Draw our score on the screen, scrolling it with the viewport
        score_text = f"Score: {self.score}"
        score_position_x = self.camera.position[0] + 10
        score_position_y = self.camera.position[1] + self.camera.viewport_height - 50

        arcade.draw_text(
            score_text,
            score_position_x,
            score_position_y,
            arcade.csscolor.BLACK,
            20,
        )

        # Draw our total calorie count on the screen, scrolling it with the viewport
        calorie_text = f"Calories: {self.total_calories}"
        calorie_position_x = self.camera.position[0] + 10
        calorie_position_y = self.camera.position[1] + self.camera.viewport_height - 80

        arcade.draw_text(
            calorie_text,
            calorie_position_x,
            calorie_position_y,
            arcade.csscolor.BLACK,
            20,
        )

        if self.game_over:
            game_over_text = "Game Over"
            game_over_position_x = self.camera.position[0] + self.camera.viewport_width / 2 - 50
            game_over_position_y = self.camera.position[1] + self.camera.viewport_height / 2
            arcade.draw_text(
                game_over_text,
                game_over_position_x,
                game_over_position_y,
                arcade.csscolor.RED,
                30,
                anchor_x="center",
                anchor_y="center"
            )

        elif self.win:
            win_text = "You Win!"
            win_position_x = (
                    self.camera.position[0] + self.camera.viewport_width / 2 - 50
            )
            win_position_y = (
                    self.camera.position[1] + self.camera.viewport_height / 2
            )
            arcade.draw_text(
                win_text,
                win_position_x,
                win_position_y,
                arcade.csscolor.GREEN,
                30,
                anchor_x="center",
                anchor_y="center",
            )

    def on_key_press(self, key, modifiers):
        """Called whenever a key is pressed."""
        if key == arcade.key.R:
            self.restart_game()
            return

        if self.game_over:
            return

        if key == arcade.key.UP or key == arcade.key.W:
            if self.physics_engine.can_jump():
                self.player_sprite.change_y = PLAYER_JUMP_SPEED

                arcade.play_sound(self.jump_sound)

        elif key == arcade.key.LEFT or key == arcade.key.A:
            self.player_sprite.change_x = -PLAYER_MOVEMENT_SPEED
        elif key == arcade.key.RIGHT or key == arcade.key.D:
            self.player_sprite.change_x = PLAYER_MOVEMENT_SPEED

    def on_key_release(self, key, modifiers):
        """Called when the user releases a key."""

        if key == arcade.key.LEFT or key == arcade.key.A:
            self.player_sprite.change_x = 0
        elif key == arcade.key.RIGHT or key == arcade.key.D:
            self.player_sprite.change_x = 0

    def center_camera_to_player(self):
        screen_center_x = self.player_sprite.center_x - (self.camera.viewport_width / 2)
        screen_center_y = self.player_sprite.center_y - (
                self.camera.viewport_height / 2
        )
        if screen_center_x < 0:
            screen_center_x = 0
        if screen_center_y < 0:
            screen_center_y = 0
        player_centered = screen_center_x, screen_center_y

        self.camera.move_to(player_centered)



    def on_update(self, delta_time):
        """Movement and game logic"""

        # Move the player with the physics engine
        self.physics_engine.update()

        # Check for game over condition (player falling off the map)
        if self.player_sprite.center_y < 0:
            self.game_over = True

        # See if we hit any apple
        apple_hit_list = arcade.check_for_collision_with_list(self.player_sprite, self.scene["Apple"])
        burger_hit_list = arcade.check_for_collision_with_list(self.player_sprite, self.scene["Burger"])

        # Loop through each apple we hit (if any) and remove it
        for apple in apple_hit_list:
            # Remove the apple
            apple.remove_from_sprite_lists()
            # Play a sound
            arcade.play_sound(self.collect_apple_sound)
            # Add one to the score
            self.score += 1
            # Add apple calories to the total calories
            self.total_calories += APPLE_CALORIES

        # Loop through each burger we hit (if any) and remove it
        for burger in burger_hit_list:
            # Remove the burger
            burger.remove_from_sprite_lists()
            # Play a sound
            arcade.play_sound(self.collect_burger_sound)
            # Subtract one from the score
            self.score -= 1
            # Add burger calories to the total calories
            self.total_calories += BURGER_CALORIES

        # Check for win condition (all apples collected and no burgers collected)
        if len(self.scene["Apple"]) == 0 and len(burger_hit_list) == 0:
               self.win = True

        # Position the camera
        self.center_camera_to_player()


def main():
    """Main function"""
    window = MyGame()
    window.setup()
    arcade.run()


if __name__ == "__main__":
    main()