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
racer2 = turtle.Turtle()

racer.forward(100)
racer.speed(2)
racer.shape('turtle')
racer.penup()
racer.color('green')
racer.left(90)
racer.forward(100)
racer.right(90)
racer.backward(100)

racer2.forward(200)
racer2.speed(6)
racer2.shape('turtle')
racer2.penup()
racer2.color('red')
racer2.right(90)
racer2.forward(100)
racer2.left(90)
racer2.backward(100)

time.sleep(5)