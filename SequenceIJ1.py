
# j = 65
# i = 1-3
# while True:
#     i = i +3
#     j = j-5
#     print(f"I={i} J={j}")
#     if j == 0:
#         break


# for i in range(1,11):
#     print(i)
import turtle
import pygame
import random
import time

# ------------------- SETTINGS -------------------
cannonsteps = 20
laser = []
aliens = []
laser_length = 10
laser_speed = 15
ALIEN_SPAWN_INTERVAL = 1.2
ALIEN_SPEED = 4
alien_timer = time.time()

# ------------------- SETUP -------------------
pygame.mixer.init()
screen = turtle.Screen()
screen.tracer(0)
screen.title("space shooter")
screen.bgcolor("black")
screen.setup(0.5, 0.75)

LEFT = -screen.window_width() / 2
RIGHT = screen.window_width() / 2
TOP = screen.window_height() / 2
BOTTOM = -screen.window_height() / 2
GUTTER = 40
FLOOR_LEVEL = 0.9 * BOTTOM

# ------------------- CANNON -------------------
cannon = turtle.Turtle()
cannon.penup()
cannon.color("dark green")
cannon.shape("square")
cannon.setposition(0, FLOOR_LEVEL)


def draw_cannon():
    cannon.clear()
    cannon.setposition(cannon.xcor(), FLOOR_LEVEL)

    cannon.turtlesize(1, 4)
    cannon.stamp()

    cannon.sety(FLOOR_LEVEL + 10)
    cannon.turtlesize(1, 1.5)
    cannon.stamp()

    cannon.sety(FLOOR_LEVEL + 20)
    cannon.turtlesize(0.8, 0.3)
    cannon.stamp()

    cannon.sety(FLOOR_LEVEL)
    screen.update()


draw_cannon()


def move_left():
    cannon.setx(cannon.xcor() - cannonsteps)
    draw_cannon()


def move_right():
    cannon.setx(cannon.xcor() + cannonsteps)
    draw_cannon()


def shooter():
    shot = turtle.Turtle()
    shot.penup()
    shot.color("orange")
    shot.shape("square")
    shot.shapesize(0.3, 1)
    shot.setheading(90)
    shot.setposition(cannon.xcor(), cannon.ycor() + 25)
    laser.append(shot)


# ------------------- ALIENS -------------------
def create_alien():
    alien = turtle.Turtle()
    alien.penup()
    alien.turtlesize(1.5)
    alien.setposition(random.randint(int(LEFT + GUTTER), int(RIGHT - GUTTER)), TOP)
    alien.shape("turtle")
    alien.setheading(-90)
    alien.color(random.random(), random.random(), random.random())
    aliens.append(alien)


# ------------------- SPRITE REMOVAL -------------------
def remove_sprite(sprite, sprite_list):
    if sprite in sprite_list:
        sprite.clear()
        sprite.hideturtle()
        sprite_list.remove(sprite)
    screen.update()


# ------------------- THE ONLY GAME LOOP -------------------
def game_loop():
    global alien_timer

    # ---- Move Lasers ----
    for shot in laser.copy():
        shot.forward(laser_speed)

        # Remove off-screen
        if shot.ycor() > TOP:
            remove_sprite(shot, laser)
            continue

        # Collision with aliens
        for alien in aliens.copy():
            if shot.distance(alien) < 20:
                remove_sprite(shot, laser)
                remove_sprite(alien, aliens)
                break  # stop checking this laser

    # ---- Move Aliens ----
    for alien in aliens.copy():
        alien.forward(ALIEN_SPEED)

        # Remove alien if it reaches bottom
        if alien.ycor() < BOTTOM:
            remove_sprite(alien, aliens)

    # ---- Spawn Aliens ----
    if time.time() - alien_timer > ALIEN_SPAWN_INTERVAL:
        create_alien()
        alien_timer = time.time()

    screen.update()
    screen.ontimer(game_loop, 20)


# ------------------- CONTROLS -------------------
screen.onkeypress(move_left, "Left")
screen.onkeypress(move_right, "Right")
screen.onkeypress(shooter, "space")
screen.onkeypress(turtle.bye, "q")
screen.listen()

# ------------------- START GAME -------------------
game_loop()
turtle.done()