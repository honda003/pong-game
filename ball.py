from turtle import Turtle


class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.shapesize(0.5, 0.5)
        self.color("blue")
        self.penup()
        self.x_move = 10
        self.y_move = 10
        
    def move(self):
        x_co = self.xcor() + self.x_move
        y_co = self.ycor() + self.y_move
        self.goto(x_co, y_co)


    def oposite_move(self):
        self.home()
        self.x_move *= -1

    def bounce_y(self):
        self.y_move *= -1

    def bounce_x(self):
        self.x_move *= -1

