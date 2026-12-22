import turtle
from turtle import Turtle

class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        with open("high_score.txt") as file:
            self.high_score=(int)(file.read())
        self.score=0
        self.color("white")
        self.penup()
        self.goto(0,220)
        self.hideturtle()
        self.update()

    def reset(self):
        if self.score>self.high_score:
            self.high_score=self.score
            with open("high_score.txt","w") as file:
                file.write(str(self.high_score))
        self.score=0
        self.update()

    def update(self):
        self.clear()
        self.write(f"High Score: {self.high_score} Score: {self.score}", align="center", font=("Courier", 20, "normal"))

    def increase(self):
        self.score+=1
        self.update()

    #def game_over(self):
        #self.goto(0,0)
        #self.write("GAME OVER!", align="center", font=("Courier", 20, "normal"))
