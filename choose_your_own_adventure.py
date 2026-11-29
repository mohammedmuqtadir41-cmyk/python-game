
user_name = input("What is your name? ")

print("\nWelcome to the Adventure Game,", user_name + "!")

game_start = input(
    "Would you like to start the game? (y/n): "
).lower()

if game_start == "n":
    print("Maybe next time. Goodbye!")

elif game_start == "y":

    print("\nYou are at the end of a lonely road.")
    direction = input(
        "Would you like to go right or left? "
    ).lower()

    if direction == "right":

        print("\nYou find a river with an old bridge.")
        choice = input(
            "Would you like to walk across the bridge "
            "or swim under it? (walk/swim): "
        ).lower()

        if choice == "walk":
            print("\nYou successfully crossed the bridge!")

            print("You discover a mysterious cave.")
            cave = input(
                "Do you want to enter the cave? (y/n): "
            ).lower()

            if cave == "y":
                print("\nInside the cave, you find two paths.")
                path = input(
                    "Choose the left path or right path: "
                ).lower()

                if path == "left":
                    print("\nYou find a chest full of gold!")
                    print("Congratulations,", user_name)
                    print("YOU WIN! You are now a millionaire!")

                elif path == "right":
                    print("\nA giant spider attacks you!")
                    print("GAME OVER! You have been eaten.")

                else:
                    print("\nYou got lost in the cave.")
                    print("GAME OVER!")

            elif cave == "n":
                print("\nYou wisely avoid the cave.")
                print("You return home safely. Adventure over!")

            else:
                print("\nYou hesitated for too long.")
                print("GAME OVER!")

        elif choice == "swim":
            print("\nA crocodile appears under the bridge!")
            print("It attacks you. GAME OVER!")

        else:
            print("\nInvalid choice. The adventure ends here.")

    elif direction == "left":

        print("\nYou discover an abandoned house.")
        choice = input(
            "Do you want to enter the house? (y/n): "
        ).lower()

        if choice == "y":
            print("\nInside, you find a locked treasure box.")
            action = input(
                "Do you want to open it or leave it? "
                "(open/leave): "
            ).lower()

            if action == "open":
                print("\nThe box contains a magical diamond!")
                print("You sell it and become incredibly rich.")
                print("YOU WIN! Congratulations,", user_name)

            elif action == "leave":
                print("\nYou leave the house safely.")
                print("Adventure over!")

            else:
                print("\nYou made the wrong choice.")
                print("GAME OVER!")

        elif choice == "n":
            print("\nYou walk away from the house.")
            print("You return home safely. Adventure over!")

        else:
            print("\nInvalid choice. GAME OVER!")

    else:
        print("\nYou stand there until nightfall.")
        print("GAME OVER!")

else:
    print("Please restart and enter y or n.")

print("\nThanks for playing,", user_name + "!")
