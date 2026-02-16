import turtle
import time
from random import randint
from time import sleep

w=turtle.Screen()
w.title("Snake Game")
w.bgcolor("black")
w.setup(width=600,height=600)
def go_up():
    global dir
    if dir!="down":
        dir="up"
def go_down():
    global dir
    if dir!="up":
        dir="down"
def go_left():
    global dir
    if dir!="right":
        dir="left"
def go_right():
    global dir
    if dir!="left":
        dir="right"
def move(dir):
    #checks that the requested direction is compatible with the current one
    t1=["up","down","left","right","stop"]
    t2=["down","up","right","left","stop"]

    if (t1.index(head.direction) != t2.index(dir)):
        head.direction=dir
    if head.direction=="up":
        y=head.ycor()
        head.sety(y+20)
    elif head.direction=="down":
        y=head.ycor()
        head.sety(y-20)
    elif head.direction=="left":
        x=head.xcor()
        head.setx(x-20)
    elif head.direction=="right":
        x=head.xcor()
        head.setx(x+20)
#snake code
head=turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("white")
head.penup()
head.goto(0,0)
head.direction ="stop"
w.listen()
w.onkeypress(go_up,"z")
w.onkeypress(go_down,"s")
w.onkeypress(go_left,"q")
w.onkeypress(go_right,"d")
segments = []
#food code
food=turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(0,100)
food.penup()
dir="stop"
while True:
    w.update()
    #check out-of-bounds
    if abs(head.ycor())==300 or abs(head.xcor())==300:
        sleep(1)
        head.goto(0,0)
        head.direction="stop"
        for i in segments:
            i.color("black")
        segments=[]
    # Check collision with head
    t=False
    for i in segments:
        if i.xcor()==head.xcor() and i.ycor()==head.ycor():
            t=True
    if t:
        sleep(1)
        head.goto(0, 0)
        head.direction = "stop"
        for i in segments:
            i.color("black")
        segments = []
    # Check collision with food
    if head.xcor() == food.xcor() and head.ycor() == food.ycor():
        # Move food
        x = randint(-14, 14)
        y = randint(-14, 14)
        food.goto(x * 20, y * 20)

        # Add new segment
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("gray")
        new_segment.penup()
        segments.append(new_segment)

    # Move tail segments from last to first
    for i in range(len(segments) - 1, 0, -1):
        segments[i].goto(segments[i - 1].xcor(), segments[i - 1].ycor())

    # Move first segment to follow head
    if segments:
        segments[0].goto(head.xcor(), head.ycor())

    # Move the head
    move(dir)

    # Control speed
    time.sleep(0.5)

w.mainloop()