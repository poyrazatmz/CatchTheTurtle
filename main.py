import turtle
import random

screen = turtle.Screen()
screen.bgcolor("light blue")

menuYazı = turtle.Turtle()
score = 0
gameOver = False
turtleList = []

scoreTurtle = turtle.Turtle()
countdown_turtle = turtle.Turtle()

clickStart = turtle.Turtle()
clickStart.shape("triangle")
clickStart.color("dark blue")
clickStart.shapesize(5, 5)


def menu():
    menuYazı.color("dark blue")
    menuYazı.penup()
    menuYazı.hideturtle()
    topHeight = screen.window_height() / 2
    y = topHeight * 0.4
    menuYazı.goto(0, y)
    menuYazı.write(arg="OYUNA BAŞLAMAK İÇİN\n            TIKLAYIN", move=False, align="center", font=('Arial', 30,))
    hideturtles()


def scoreTurtleSet():
    global scoreTurtle
    scoreTurtle.color("dark blue")
    scoreTurtle.hideturtle()
    scoreTurtle.penup()
    topHeight = screen.window_height() / 2
    y = topHeight * 0.9
    scoreTurtle.goto(0, y)
    scoreTurtle.clear()  # Önceki yazıları temizle
    scoreTurtle.write(arg="Score:0", move=False, align="center", font=('Arial', 15,))


gridSize = 10


def makeTurtle(x, y):
    t1 = turtle.Turtle()

    def clicking(x, y):
        global score
        if not gameOver:
            score += 1
            scoreTurtle.clear()
            scoreTurtle.write(arg=f"Score:{score}", move=False, align="center", font=('Arial', 15,))

    t1.onclick(clicking)
    t1.penup()
    t1.shape("turtle")
    t1.shapesize(2, 2)
    t1.color("dark green")
    t1.goto(x * gridSize, y * gridSize)
    t1.hideturtle()
    turtleList.append(t1)


xCord = [-20, -10, 0, 10, 20]
yCord = [20, 10, 0, -10, -20]


def turtleCords():
    for x in xCord:
        for y in yCord:
            makeTurtle(x, y)


def hideturtles():
    for t1 in turtleList:
        t1.hideturtle()


def showturtlesrandom():
    if not gameOver:
        hideturtles()
        random.choice(turtleList).showturtle()
        screen.ontimer(showturtlesrandom, 500)


def countdown(time):
    global gameOver
    countdown_turtle.color("dark blue")
    countdown_turtle.hideturtle()
    countdown_turtle.penup()
    topHeight = screen.window_height() / 2
    y = topHeight * 0.9
    countdown_turtle.goto(0, y - 30)

    if time > 0:
        countdown_turtle.clear()
        countdown_turtle.write(arg=f"Time:{time}", move=False, align="center", font=('Arial', 15,))
        screen.ontimer(lambda: countdown(time - 1), 1000)
    else:
        gameOver = True
        countdown_turtle.clear()
        hideturtles()
        countdown_turtle.write(arg="GAME OVER", move=False, align="center", font=('Arial', 15,))


def hideMenu():
    clickStart.hideturtle()
    menuYazı.clear()
    menuYazı.hideturtle()


def click1(x, y):
    hideMenu()


    scoreTurtle.penup()
    scoreTurtle.hideturtle()
    countdown_turtle.penup()
    countdown_turtle.hideturtle()

    scoreTurtleSet()

    turtle.tracer(0)
    turtleCords()

    hideturtles()
    turtle.tracer(1)

    showturtlesrandom()
    countdown(10)



menu()
clickStart.onclick(click1)

turtle.mainloop()