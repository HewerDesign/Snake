from turtle import Turtle

ALIGNMENT = "center"
FONT = ('courier', 18, 'normal')
GAME_OVER_FONT = ('courier', 30, 'normal')
START_GAME_FONT = ('courier', 30, 'normal')

class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 0
        with open("data.txt") as data:
            self.high_score = int(data.read())
        self.hideturtle()
        self.penup()
        self.goto(0,270)
        self.color("white")
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.write(arg=f"Score: {self.score} High Score: {self.high_score}", move=False, align=ALIGNMENT, font=FONT)

    def reset(self):
        if self.score > self.high_score:
            self.high_score = self.score
            with open("data.txt", mode="w") as data:
                data.write(f"{self.high_score}")
        self.score = 0
        self.update_scoreboard()
    def increase_score(self):
        self.score += 1
        self.clear()
        self.update_scoreboard()

    # def start_game(self):
    #     self.goto(0, 0)
    #     self.write("Press ENTER to start", move=False, align=ALIGNMENT, font=START_GAME_FONT)
