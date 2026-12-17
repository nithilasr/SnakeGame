from turtle import Turtle
import random
class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("red")
        self.shapesize(0.5,0.5)
        self.penup()
        self.speed("fastest")
        self.refresh()


    def refresh(self):
        self.clear()
        x_cor = random.randint(-275, 275)
        y_cor = random.randint(-225, 225)
        self.goto(x_cor, y_cor)