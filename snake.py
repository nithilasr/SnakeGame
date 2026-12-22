from turtle import Turtle
START_POS=[(0,0),(-20,0),(-40,0)]
MOVE_DISTANCE=20
UP=90
DOWN=270
LEFT=180
RIGHT=0

class Snake:
    def __init__(self):
        self.segments=[]
        self.create()
        self.head=self.segments[0]

    def create(self):
            for pos in START_POS:
                    self.add(pos)

    def move(self):
        for segment_no in range(len(self.segments)-1,0,-1):
                new_x=self.segments[segment_no-1].xcor()
                new_y=self.segments[segment_no-1].ycor()
                self.segments[segment_no].goto(new_x,new_y)
        self.head.forward(MOVE_DISTANCE)

    def up(self):
        if self.head.heading()!=DOWN:
            self.head.setheading(UP)

    def down(self):
        if self.head.heading()!=UP:
            self.head.setheading(DOWN)

    def left(self):
        if self.head.heading()!=RIGHT:
            self.head.setheading(LEFT)

    def right(self):
        if self.head.heading()!=LEFT:
            self.head.setheading(RIGHT)

    def add(self,pos):
        new_part = Turtle("square")
        new_part.color("white")
        new_part.penup()
        new_part.goto(pos)
        self.segments.append(new_part)

    def reset(self):
        for segment in self.segments:
            segment.goto(1000,1000)
        self.segments.clear()
        self.create()
        self.head=self.segments[0]

    def extend(self):
        self.add(self.segments[-1].position())