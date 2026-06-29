import turtle
import pygame
import random
import time
cannonsteps = 10
laser = []
aliens = []
laser_length = 10
laser_speed = 10
ALIEN_SPAWN_INTERVAL = 1.2  # Seconds
ALIEN_SPEED = 4
alien_timer = time.time()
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
cannon = turtle.Turtle()
cannon.penup()
cannon.color("dark green")
cannon.shape("square")
cannon.setposition(0, FLOOR_LEVEL)
cannon.turtlesize(1, 4)  # Base
cannon.stamp()
cannon.sety(FLOOR_LEVEL + 10)
cannon.turtlesize(1, 1.5)  # Next tier
cannon.stamp()
cannon.sety(FLOOR_LEVEL + 20)
cannon.turtlesize(0.8, 0.2)  # Tip of cannon
cannon.stamp()
cannon.sety(FLOOR_LEVEL)
def draw_cannon():
    cannon.clear()
    cannon.turtlesize(1, 4)  # Base
    cannon.stamp()
    cannon.sety(FLOOR_LEVEL + 10)
    cannon.turtlesize(1, 1.5)  # Next tier
    cannon.stamp()
    cannon.sety(FLOOR_LEVEL + 20)
    cannon.turtlesize(0.8, 0.3)  # Tip of cannon
    cannon.stamp()
    cannon.sety(FLOOR_LEVEL)
    screen.update()
def move_left():
    cannon.setx(cannon.xcor()-cannonsteps)
    draw_cannon()

def move_right():
    cannon.setx(cannon.xcor() + cannonsteps)
    draw_cannon()

def shooter():
    shoot = turtle.Turtle()
    shoot.penup()
    shoot.color("orange")
    shoot.hideturtle()
    shoot.setposition(cannon.xcor(), cannon.ycor())
    shoot.setheading(90)
    shoot.forward(20)
    shoot.pendown()
    laser.append(shoot)
    shoot.pendown()
    shoot.pensize(5)

def move_shooter(shoot):
    shoot.clear()
    shoot.forward(laser_speed)
    shoot.forward(laser_length)
    shoot.forward(-laser_length)


screen.onkeypress(move_left, "Left")
screen.onkeypress(move_right, "Right")
screen.onkeypress(shooter,"space")
screen.onkeypress(turtle.bye, "q")
screen.listen()




def create_alien():
    alienturt = turtle.Turtle()
    alienturt.penup()
    alienturt.turtlesize(1.5)
    alienturt.setposition(
        random.randint(
            int(LEFT + GUTTER),
            int(RIGHT - GUTTER),
        ),
        TOP,
    )
    alienturt.shape("turtle")
    alienturt.setheading(-90)
    alienturt.color(random.random(), random.random(), random.random())
    aliens.append(alienturt)






def game_loop():
    for shoot in laser:
        move_shooter(shoot)
    screen.update()
    screen.ontimer(game_loop, 20)


def _loop():
    global alien_timer

    # Spawn new aliens when time interval elapsed
    if time.time() - alien_timer > ALIEN_SPAWN_INTERVAL:
        create_alien()
        alien_timer = time.time()

    screen.update()

    # Repeat loop
    screen.ontimer(_loop, 20)

# Start the loop (still not called "game_loop")
def alien_loop():


    # Move all aliens
    for alienturt in aliens:
        alienturt.forward(ALIEN_SPEED)

    # Update the screen
    screen.update()

    # Schedule next frame
    screen.ontimer(alien_loop, 20)  #



  # starting time

def shot():
    # Move all shots
    for shoot in laser.copy():
        move_shooter(shoot)

        # Remove shot if it goes off screen
        if shoot.ycor() > TOP:
            shoot.clear()
            shoot.hideturtle()
            laser.remove(shoot)
            turtle.turtles().remove(shoot)

        # Check collision with aliens
        for alienturt in aliens.copy():
            if shoot.distance(alienturt) < 20:
                # Remove alien
                alienturt.hideturtle()
                aliens.remove(alienturt)

                # Remove shot
                shoot.hideturtle()
                laser.remove(shoot)
                turtle.turtles().remove(shoot)
                break  # stop checking this shot

    screen.update()

    # Keep updating (no while True)
    screen.ontimer(_loop, 20)

def remove_sprite(sprite, sprite_list):
    if sprite in sprite_list:
        sprite.clear()
        sprite.hideturtle()
        sprite_list.remove(sprite)
    screen.update()
def alien_vanish():
    global alien_timer

    for shoot in laser.copy():
        move_shooter(shoot)

        # Laser off-screen
        if shoot.ycor() > TOP:

            remove_sprite(shoot, laser)
            continue  # go to next laser

        # Collision with aliens
        for alienturt in aliens.copy():
            print("for")
            if shoot.distance(alienturt) < 20:
                print("20")
                remove_sprite(shoot, laser)
                remove_sprite(alienturt, aliens)


    # --- Example alien spawning ---
    # if time.time() - alien_timer > ALIEN_SPAWN_INTERVAL:
    #     create_alien()
    #     alien_timer = time.time()
    #
    # screen.update()

    # Schedule next frame (~50 FPS)
    # screen.ontimer(_loop, 20)



draw_cannon()
game_loop()
_loop()
alien_loop()
shot()
alien_vanish()
turtle.done()