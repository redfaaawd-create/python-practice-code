# # import turtle
# # turtle_object = turtle.Turtle()
# #
# # # turtle_object.forward(100)
# # # turtle_object.left(90)
# # # turtle_object.forward(100)
# # # turtle_object.left(90)
# # # turtle_object.forward(100)
# # # turtle_object.right(90)
# # # turtle_object.forward(70)
# # # turtle_object.left(130)
# # # turtle_object.forward(150)
# # # turtle_object.left(130)
# # # turtle_object.forward(150)
# # # turtle_object.left(130)
# # # turtle_object.forward(50)
# #
#
#
#
#
# turtle.done()

import turtle

# setup
t = turtle.Turtle()
t.speed(3)

# rectangle part
t.forward(200)
t.left(90)
t.forward(80)
t.right(90)

# arrow head
t.forward(80)
t.left(120)
t.forward(120)
t.left(120)
t.forward(120)
t.left(120)
t.forward(80)
t.right(90)

# finish rectangle
t.forward(80)
t.left(90)
t.forward(200)

t.end_fill()

t.hideturtle()
turtle.done()