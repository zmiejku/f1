import platform
import random
import turtle

if platform.system() == "Windows":
    import winsound


# --- CONFIGURATION ---
WINDOW_SIZE = 700
BOUNDARY = 260
SPAWN_LIMIT = 240
NORMAL_STEP = 35
TURBO_STEP = 55
TURBO_MOVES_DURATION = 5
CATCH_DISTANCE = 45

REWARD_COLORS = ["#FFC107", "#00BCD4", "#8BC34A", "#FF5722", "#E91E63"]


def play_turbo_sound() -> None:
    """Play a rising three-tone sound when collecting a reward."""
    if platform.system() == "Windows":
        winsound.Beep(523, 70)
        winsound.Beep(659, 70)
        winsound.Beep(880, 120)
    else:
        print("\a", end="", flush=True)


def create_f1_shape(with_turbo: bool = False) -> turtle.Shape:
    """Build the F1 car compound shape pointing UP (North)."""
    shape = turtle.Shape("compound")

    # Exhaust flames (drawn first so they appear under the rear wing)
    if with_turbo:
        flames = [
            (((-11, -28), (-2, -28), (-6, -46)), "#FF5722", "#E64A19"),
            (((2, -28), (11, -28), (6, -46)), "#FF5722", "#E64A19"),
            (((-8, -28), (-4, -28), (-6, -38)), "#FFEB3B", "#FFEB3B"),
            (((4, -28), (8, -28), (6, -38)), "#FFEB3B", "#FFEB3B"),
        ]
        for coords, fill, outline in flames:
            shape.addcomponent(coords, fill, outline)

    # Car body parts
    body_parts = [
        (((-16, -28), (16, -28), (16, -22), (-16, -22)), "#B71C1C", "black"),  # Rear wing
        (((-11, -22), (11, -22), (11, -2), (4, 24), (-4, 24), (-11, -2)), "#E53935", "black"),  # Chassis
        (((-15, 22), (15, 22), (15, 27), (-15, 27)), "#FFFFFF", "black"),  # Front wing
        (((-5, -10), (5, -10), (4, 4), (-4, 4)), "#212121", "black"),  # Cockpit
        (((-3, -5), (3, -5), (3, 1), (-3, 1)), "#FFEB3B", "black"),  # Driver helmet
    ]
    for coords, fill, outline in body_parts:
        shape.addcomponent(coords, fill, outline)

    # Wheels
    wheels = [
        ((12, -21), (19, -21), (19, -9), (12, -9)),    # Rear right
        ((-19, -21), (-12, -21), (-12, -9), (-19, -9)), # Rear left
        ((10, 9), (16, 9), (16, 19), (10, 19)),        # Front right
        ((-16, 9), (-10, 9), (-10, 19), (-16, 19)),    # Front left
    ]
    for coords in wheels:
        shape.addcomponent(coords, "#212121", "black")

    return shape


class F1Game:
    def __init__(self) -> None:
        self.score = 0
        self.turbo_moves_left = 0

        # Setup screen
        self.screen = turtle.Screen()
        self.screen.title("F1 Racing - Arrow Keys Trainer")
        self.screen.bgcolor("#ECEFF1")
        self.screen.setup(width=WINDOW_SIZE, height=WINDOW_SIZE)

        # Register car shapes
        self.screen.register_shape("f1_normal", create_f1_shape(with_turbo=False))
        self.screen.register_shape("f1_turbo", create_f1_shape(with_turbo=True))

        # Setup player car
        self.player = turtle.Turtle()
        self.player.shape("f1_normal")
        self.player.shapesize(1.5, 1.5)
        self.player.penup()
        self.player.speed(0)
        self.player.setheading(90)

        # Setup collectible dot
        self.reward = turtle.Turtle()
        self.reward.shape("circle")
        self.reward.color("#FFC107")
        self.reward.shapesize(1.6, 1.6)
        self.reward.penup()
        self.reward.speed(0)
        self.reward.goto(120, 120)

        # Setup scoreboard
        self.hud = turtle.Turtle()
        self.hud.hideturtle()
        self.hud.penup()
        self.hud.goto(0, 290)
        self.update_hud(f"F1 Score: {self.score}")

        self.bind_controls()

    def bind_controls(self) -> None:
        self.screen.listen()
        self.screen.onkey(lambda: self.move(90), "Up")
        self.screen.onkey(lambda: self.move(270), "Down")
        self.screen.onkey(lambda: self.move(180), "Left")
        self.screen.onkey(lambda: self.move(0), "Right")

    def update_hud(self, text: str) -> None:
        self.hud.clear()
        self.hud.write(text, align="center", font=("Arial", 24, "bold"))

    def move(self, angle: int) -> None:
        self.player.setheading(angle)
        step = TURBO_STEP if self.turbo_moves_left > 0 else NORMAL_STEP

        # Check screen boundaries before moving
        if (
            (angle == 90 and self.player.ycor() < BOUNDARY)
            or (angle == 270 and self.player.ycor() > -BOUNDARY)
            or (angle == 180 and self.player.xcor() > -BOUNDARY)
            or (angle == 0 and self.player.xcor() < BOUNDARY)
        ):
            self.player.forward(step)

        # Handle turbo countdown
        if self.turbo_moves_left > 0:
            self.turbo_moves_left -= 1
            if self.turbo_moves_left == 0:
                self.player.shape("f1_normal")
                self.update_hud(f"F1 Score: {self.score}")

        self.check_collision()

    def check_collision(self) -> None:
        if self.player.distance(self.reward) < CATCH_DISTANCE:
            self.score += 1
            play_turbo_sound()

            # Activate turbo boost
            self.turbo_moves_left = TURBO_MOVES_DURATION
            self.player.shape("f1_turbo")

            # Relocate and recolor reward
            new_x = random.randint(-SPAWN_LIMIT, SPAWN_LIMIT)
            new_y = random.randint(-SPAWN_LIMIT, SPAWN_LIMIT)
            self.reward.goto(new_x, new_y)
            self.reward.color(random.choice(REWARD_COLORS))

            self.update_hud(f"🔥 TURBO! 🔥 Score: {self.score}")

    def run(self) -> None:
        self.screen.mainloop()


if __name__ == "__main__":
    game = F1Game()
    game.run()
