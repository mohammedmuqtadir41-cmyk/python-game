import random
options = ["rock", "paper" , "scissor"]

user_wins = 0
computer_wins = 0


while True :
    user_input = input("Type rock/paper/scissor or Q to quit the game ").lower()

    if user_input == "q" :
        break

    if user_input not in  options:
        continue

    random_number = random.randint(0,2)
    # 0 = rock , 1 = paper and 2 = scissor
    computer_pick = options[random_number] 

    print("Computer picked",computer_pick)

    if user_input == computer_pick :
        print("Its a tie")

    if user_input == "rock" and computer_pick == "scissor":
        print("you have won")
        user_wins += 1
    elif user_input == "paper" and computer_pick == "rock":
        print("you have lost")
        user_wins += 1
    elif user_input == "scissor" and computer_pick == "paper":
        print("you have won")
        user_wins += 1
    else :
        print("you have lost")
        computer_wins += 1


print("you have won",user_wins,"times")
print("computer has won",computer_wins,"times")
print("Goodbye")