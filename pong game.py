import turtle as t
# Set up a player scoreboard
player_A_score = 0
player_B_score = 0

# Constants variables for the game
PADDLE_MOVE_DISTANCE = 90
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
BALL_MOVE_SPEED = 0.2
PADDLE_WIDTH = 5
PADDLE_HEIGHT = 1
PADDLE_COLOR = "blue"
BALL_COLOR = "red"
SCORE_FONT = ("Arial", 24, "bold")

# Create a window screen for the game
window = t.Screen()
window.title("Ping Pong Game")
window.bgcolor("black")
window.setup(width=SCREEN_WIDTH, height=SCREEN_HEIGHT)
window.tracer(0)

# Create a paddle for the game
def create_paddle(x, y):
    paddle = t.Turtle()
    paddle.speed(0)
    paddle.shape("square")
    paddle.color(PADDLE_COLOR)
    paddle.shapesize(stretch_wid=PADDLE_WIDTH, stretch_len=PADDLE_HEIGHT)
    paddle.penup()
    paddle.goto(x, y)
    return paddle

left_paddle = create_paddle(-350, 0)
right_paddle = create_paddle(350, 0)

# Create a ball
ball = t.Turtle()
ball.shape("circle")
ball.color(BALL_COLOR)
ball.penup()
ball.goto(5, 5)
ball_x_direction = BALL_MOVE_SPEED
ball_y_direction = BALL_MOVE_SPEED

# Code for scoreboard
pen = t.Turtle()
pen.speed(0)
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
pen.write("Score", align="center", font=("Arial", 24, "bold"))

# Code for moving the paddle

def move_paddle(paddle, direction):
    y = paddle.ycor() + (PADDLE_MOVE_DISTANCE * direction)
    paddle.sety(y)

def left_paddle_Up():
    move_paddle(left_paddle, 1)

def left_paddle_Down():
    move_paddle(left_paddle, -1)

def right_paddle_Up():
    move_paddle(right_paddle, 1)

def right_paddle_Down():
    move_paddle(right_paddle, -1)

# Assigning keys to play
window.listen()
window.onkeypress(left_paddle_Up, "w")
window.onkeypress(left_paddle_Down, "s")
window.onkeypress(right_paddle_Up, "Up")
window.onkeypress(right_paddle_Down, "Down")
# Main game loop
while True:
    window.update()
    # moving the ball
    ball.setx(ball.xcor() + ball_x_direction)
    ball.sety(ball.ycor() + ball_y_direction)

    # Set up border
    if ball.ycor() > 290:
        ball.sety(290)
        ball_y_direction *= -1
    if ball.ycor() < -290:
        ball.sety(-290)
        ball_y_direction *= -1

    if ball.xcor() > 390:
        ball.goto(0, 0)
        ball_x_direction *= -1
        player_A_score += 1
        pen.clear()
        pen.write("Player A: {}         Player B: {} ".format(player_A_score, player_B_score), align="center", font=("Monaco", 24, "bold"))

    if ball.xcor() < -390:
        ball.goto(0, 0)
        ball_x_direction *= -1
        player_B_score += 1
        pen.clear()
        pen.write("Player A: {}         Player B: {} ".format(player_A_score, player_B_score), align="center", font=("Monaco", 24, "bold"))

    # Handling collision
    if (335 < ball.xcor() < 355) and (right_paddle.ycor() - 30 < ball.ycor() < right_paddle.ycor() + 30):
        ball.setx(335)
        ball_x_direction *= -1

    if (-355 < ball.xcor() < -335) and (left_paddle.ycor() - 30 < ball.ycor() < left_paddle.ycor() + 30):
        ball.setx(-335)
        ball_x_direction *= -1