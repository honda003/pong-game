from turtle import Turtle, Screen
from padel import Paddle
from ball import Ball
import time
from score_board import ScoreBoard



# Screen Setup

s = Screen()

s.setup(800, 600)
s.bgcolor("black")
s.title("Pong Game")
s.tracer(0)
n = -300
for _ in range(25):
    t = Turtle()
    t.shape("square")
    t.shapesize(1, 1000000000000)
    t.color("white")
    t.penup()
    t.goto(0, n)
    t.setheading(90)
    t.width(5)
    t.pendown()
    t.forward(20)
    t.penup()
    n = n + 45
    if n == 300:
        break


# Paddle creation
r_paddle = Paddle((350, 0))
l_paddle = Paddle((-350, 0))

#  Moving the paddle functions

s.listen()
s.onkey(r_paddle.up, "Up")
s.onkey(r_paddle.down, "Down")
s.onkey(l_paddle.up, "w")
s.onkey(l_paddle.down, "s")

# Ball creation
b = Ball()
# score creation
x = ScoreBoard()
x.update_score()

game_is_on = True
n = 0.1
while game_is_on:
    time.sleep(n)
    s.update()
    b.move()
    if r_paddle.ycor() > 250:
        r_paddle.setposition(350, 250)
    elif l_paddle.ycor() > 250:
        l_paddle.setposition(-350, 250)
    if r_paddle.ycor() < -250:
        r_paddle.setposition(350, -250)
    elif l_paddle.ycor() < -250:
        l_paddle.setposition(-350, -250)

    if b.ycor() == 280 or b.ycor() ==-280:
        b.bounce_y()

    if b.distance(r_paddle) < 50 and b.xcor() > 320 or b.distance(l_paddle) < 50 and b.xcor() < -320:
        b.bounce_x()
        n *= 0.9

    if b.xcor() > 340:
        b.oposite_move()
        x.l_point()
        n = 0.1

    if b.xcor() < -340:
        b.oposite_move()
        x.r_point()
        n = 0.1






    s.update()


s.exitonclick()