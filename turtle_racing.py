import turtle
import time
WIDTH, HEIGHT = 500, 500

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

def init_number_of_racers() :
    screen = turtle.Screen()
    screen.setup(WIDTH, HEIGHT)
    screen.title("turtle racing game ")
            


racers = number_of_racers()
init_number_of_racers()

racer = turtle.Turtle()
racer.forward(100)
time.sleep(5)