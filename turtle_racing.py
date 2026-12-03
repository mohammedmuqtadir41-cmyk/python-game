import turtle
import time
import random

WIDTH, HEIGHT = 500, 500
COLORS = ["red", "blue", "green", "orange", "purple", "yellow", "pink", "cyan"]

def number_of_racers() :
    racers = 0
    while True:
        racers = input('enter the number of racers( 2 - 10 ): ')
        if racers.isdigit() :
            racers = int(racers)
        else:
            print("please enter a number")
            continue

        if 2 <= racers <= 10 :
            return racers
        else:
            print("please enter a number in the range (2 - 10)")


def create_turtles(colors):
    racers = []
    spacingx = WIDTH // (len(colors) + 1)
    for i, color in enumerate (colors):
        racer = turtle.Turtle()
        racer.color(color)
        racer.shape('turtle')
        racer.speed(2)
        racer.left(90)
        racer.penup()
        racer.setpos(-WIDTH//2 + (i + 1) * spacingx, -HEIGHT//2 + 20)
        racer.pendown()
        racers.append(racer)
        

    return racer

def init_number_of_racers() :
    screen = turtle.Screen()
    screen.setup(WIDTH, HEIGHT)
    screen.title("turtle racing game ")

racers = number_of_racers()
init_number_of_racers()


random.shuffle(COLORS)
colors = COLORS[:racers]

racers = create_turtles(colors)

print(colors)