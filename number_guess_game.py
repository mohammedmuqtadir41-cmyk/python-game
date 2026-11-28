import random

top_of_range = input("Type a range of the game: ")

if top_of_range.isdigit() :
    top_of_range = int(top_of_range)

    if top_of_range <= 0:
        print("Please type a number greater than 0 :) ")
        quit();
else :
    print("Please enter a digit next time")
    quit()


random_number = random.randint(0, top_of_range);
guesses = 0

while True:
    user_guess = input("Make a guess:")
    guesses += 1

    if user_guess.isdigit() :
        user_guess = int(user_guess)
    else :
        print("Please enter a digit next time")
        continue

    if user_guess == random_number:
        print("You got it")
        break
    elif user_guess > random_number:
        print("Hint : try going lower")
    else:
        print("Hint : try going higher")

# print("You took " + str(guesses) + " to guess the number")
print("You took",guesses,"to guess the number")