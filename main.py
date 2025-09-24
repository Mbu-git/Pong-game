import time
from turtle import Screen, Turtle
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard

screen = Screen()
screen.title("Pong")
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.tracer(0)

right_paddle = Paddle(position=(350, 0))
left_paddle = Paddle(position=(-350,0))
pong_ball = Ball(position=(0,0))
r_score = Scoreboard()
l_score = Scoreboard()

screen.listen()
screen.onkey(fun=left_paddle.go_up,key="w")
screen.onkey(fun=left_paddle.go_down,key= "s")
screen.onkey(fun=right_paddle.go_up,key="Up")
screen.onkey(fun=right_paddle.go_down,key= "Down")

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    pong_ball.move_ball()
    # Collision right paddle
    if pong_ball.xcor()> 320 and pong_ball.distance(right_paddle) < 50:
        pong_ball.bounce_x()
    # Collision left paddle
    elif pong_ball.xcor()< -320 and pong_ball.distance(left_paddle) < 50:
        pong_ball.bounce_x()
    # Collision with walls
    elif pong_ball.ycor()== 280 or pong_ball.ycor() ==-280:
        pong_ball.bounce_y()
    elif pong_ball.xcor()>380:
        Scoreboard.l_point(l_score)
        pong_ball.home()
        pong_ball.bounce_x()
        continue
    elif pong_ball.xcor() <-380:
        Scoreboard.r_point(r_score)
        pong_ball.home()
        pong_ball.bounce_x()
        continue


screen.exitonclick()