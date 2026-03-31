import time
from turtle import Screen
from food import Food
from scoreboard import Scoreboard
from snake import Snake

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Hungry Caterpillar")
screen.tracer(0)

snake = Snake()
food = Food()
scoreboard = Scoreboard()

headings = [0, 90, 180, 270]

screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right,"Right")

# ---My code for the above snake creation---
# for snake_piece in range (0,3):
#     x_list = [0, -20, -40]
#     snake = Turtle("square")
#     snake.color("white")
#     snake.setx(x_list[snake_piece])

# scoreboard.start_game()
# game_running = False
#
# input("Press ENTER to start")
game_running = True

while game_running:

    time.sleep(0.1)
    snake.move()
    screen.update()

    # Detect collision with food.
    if snake.head.distance(food) < 15:
        food.refresh()
        snake.extend()
        scoreboard.increase_score()

    # Detect collision with wall.
    # If snake hits the side wall, it wraps to the opposite edge and continues.
    # if snake.head.xcor() > 280:
    #     # snake.head.goto(x=-280, y=snake.head.ycor())
    # elif snake.head.xcor() < -280:
    #     # snake.head.goto(x=280, y=snake.head.ycor())
    # elif snake.head.ycor() > 280:
    #     # snake.head.goto(x=snake.head.xcor(), y=-280)
    # elif snake.head.ycor() < -280:
        # snake.head.goto(x=snake.head.xcor(), y=280)

    #If snake hits wall, game over:
    if snake.head.xcor() > 280 or snake.head.xcor() < -280 or snake.head.ycor() > 280 or snake.head.ycor() < -280:
        scoreboard.reset()
        snake.reset()

    # Detect collision with tail.
    for segment in snake.segments[1:]:
        if snake.head.distance(segment) < 10:
            scoreboard.reset()
            snake.reset()

screen.exitonclick()
