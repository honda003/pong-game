from turtle import Turtle


class Paddle(Turtle):
    def __init__(self, position):
        super().__init__()
        self.setheading(90)
        self.shape("square")
        self.shapesize(1, 5)
        self.color("white")
        self.penup()
        self.goto(position)
        self.pendown()
        self.penup()


    def up(self):
        self.setheading(90)
        self.forward(20)

    def down(self):
        self.setheading(90)
        self.backward(20)
       