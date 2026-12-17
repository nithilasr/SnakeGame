from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import Scoreboard
import time

screen=Screen()
screen.bgcolor("black")
screen.setup(width=600,height=500)
screen.title("My Snake Game")
screen.tracer(0)

snake=Snake()
screen.listen()
screen.onkey(snake.up,"Up")
screen.onkey(snake.down,"Down")
screen.onkey(snake.left,"Left")
screen.onkey(snake.right,"Right")

food=Food()
scoreboard=Scoreboard()
game_running=True

while game_running:
    screen.update()
    time.sleep(0.13)
    snake.move()

    if snake.head.distance(food)<16:
        food.refresh()
        snake.extend()
        scoreboard.increase()

    if snake.head.xcor()>280 or snake.head.xcor()<-280 or snake.head.ycor()>220 or snake.head.ycor()<-220:
        game_running=False
        scoreboard.game_over()

    for segment in snake.segments:
        if segment==snake.head:
            pass
        elif snake.head.distance(segment)<10:
            game_running=False
            scoreboard.game_over()
screen.exitonclick()











