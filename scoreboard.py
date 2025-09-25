from turtle import Turtle
allignment="center"
font=("Arial",20,"normal")
class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.score=0
        self.color("white")
        self.penup()
        self.goto(0,270)
        self.update_scoreboard()
        self.hideturtle()
    
    def update_scoreboard(self):
        self.write(f"score : {self.score}", align=allignment, font=font)
    
    def game_over(self):
        self.goto(0,0)
        self.write("Game Over",align=allignment,font=font)

        
    def increase_score(self):
        self.score+=1
        self.clear()
        self.update_scoreboard()