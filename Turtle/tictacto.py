

import tkinter.messagebox as messagebox
import turtle
import pygame

pygame.mixer.init()
sound_x = pygame.mixer.Sound("pencil-44822.mp3")
sound_win = pygame.mixer.Sound("spin-complete-295086.mp3")

screen = turtle.Screen()
screen.title("Samin's tic tac to 🐢")
screen.bgpic("woodennewbg.gif")
screen.setup(width=600, height=600)

pen = turtle.Turtle()
pen.pensize(5)
pen.hideturtle()

pen.penup()
pen.goto(-100, 300)
pen.pendown()
pen.goto(-100, -300)
pen.penup()
pen.goto(100, 300)
pen.pendown()
pen.goto(100, -300)

pen.penup()
pen.goto(-300, 100)
pen.pendown()
pen.goto(300, 100)
pen.penup()
pen.goto(-300, -100)
pen.pendown()
pen.goto(300, -100)
pen.penup()

board = [["" for _ in range(3)] for _ in range(3)]
current_player = "X"
game_over = False

def draw_x(x, y):
    t = turtle.Turtle()
    sound_x.play()
    t.hideturtle()
    t.pensize(5)
    t.color("red")
    t.penup()
    t.goto(x - 60, y + 60)
    t.pendown()
    t.goto(x + 60, y - 60)
    t.penup()
    t.goto(x + 60, y + 60)
    t.pendown()
    t.goto(x - 60, y - 60)


def draw_o(x, y):
    t = turtle.Turtle()
    sound_x.play()
    t.hideturtle()
    t.pensize(5)
    t.color("blue")
    t.penup()
    t.goto(x, y - 60)
    t.pendown()
    t.circle(60)

def check_winner():
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != "":
            return board[i][0]
        if board[0][i] == board[1][i] == board[2][i] != "":
            return board[0][i]
    if board[0][0] == board[1][1] == board[2][2] != "":
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != "":
        return board[0][2]
    for row in board:
        for cell in row:
            if cell == "":
                return None
    return "Draw"

def get_cell(x, y):
    col = int((x + 300) // 200)
    row = int((-y + 300) // 200)
    if 0 <= row < 3 and 0 <= col < 3:
        return row, col
    return None, None

def click_handler(x, y):
    global current_player, game_over
    if game_over:
        return
    row, col = get_cell(x, y)
    if row is None or board[row][col] != "":
        return
    center_x = -200 + col * 200
    center_y = 200 - row * 200
    if current_player == "X":
        draw_x(center_x, center_y)
        board[row][col] = "X"
        current_player = "O"
    else:
        draw_o(center_x, center_y)
        board[row][col] = "O"
        current_player = "X"
    winner = check_winner()
    if winner:
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        t.goto(0, -260)
        t.color("green")
        if winner == "Draw":
            t.write("It's a Draw!", align="center", font=("Arial", 24, "bold"))
            answer = messagebox.askyesno("You drew the match!", "nice try! You drew the game!\nDo you want to play again?")
        else:
            sound_win.play()
            t.write(f"{winner} Wins! 🎉", align="center", font=("Arial", 24, "bold"))
            answer = messagebox.askyesno("You Win!", f"Congratulations! {winner}  won the game!\nDo you want to play again?")
        game_over = True


screen.onclick(click_handler)
turtle.done()
