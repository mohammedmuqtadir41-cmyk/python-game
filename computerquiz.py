print("Welcome to my Game!")

playing = input("Do you want to play the game? y/n  ")
score = 0

if playing.lower() != 'yes':
    exit()

print("Okay! lets play :) ")

answer = input("what does cpu stands for? ")

if answer.lower() == "central processing unit" :
    print("Correct!")
    score += 1
else :
    print("Incorrect!")

answer = input("what does gpu stands for? ")

if answer.lower() == "grpahics processing unit" :
    print("Correct!")
    score += 1
else :
    print("Incorrect!")

answer = input("what does ram stands for? ")

if answer.lower() == "random access memory" :
    print("Correct!")
    score += 1
else :
    print("Incorrect!")

answer = input("what does rom stands for? ")

if answer.lower() == "dont know" :
    print("Correct!")
    score += 1
else :
    print("Incorrect!")

print("You got" + score + "answers right")