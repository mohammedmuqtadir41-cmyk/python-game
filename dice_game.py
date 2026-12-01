
import random


def roll():
    return random.randint(1, 6)


def get_players():
    while True:
        players = input("Enter number of players (2-4): ")

        if players.isdigit() and 2 <= int(players) <= 4:
            return int(players)

        print("Invalid input! Choose between 2 and 4 players.")


def show_scores(scores):
    print("\n===== SCOREBOARD =====")

    for i, score in enumerate(scores):
        print(f"Player {i + 1}: {score} points")

    print("======================\n")


def play_game():
    max_score = 50
    players = get_players()
    scores = [0] * players

    print(f"\nFirst player to reach {max_score} points wins!")

    while max(scores) < max_score:

        for player_idx in range(players):
            print(f"\n--- Player {player_idx + 1}'s turn ---")
            print(f"Your total score: {scores[player_idx]}")

            turn_score = 0

            while True:
                choice = input("Roll the dice? (y/n): ").lower()

                if choice == "n":
                    print(f"You banked {turn_score} points!")
                    break

                elif choice == "y":
                    value = roll()
                    print(f"You rolled a {value}!")

                    if value == 1:
                        print("Bad luck! You lose this turn's points.")
                        turn_score = 0
                        break

                    turn_score += value
                    print(f"Turn points: {turn_score}")
                    print(
                        f"Points if you stop: "
                        f"{scores[player_idx] + turn_score}"
                    )

                else:
                    print("Please enter y or n.")
                    continue

            # Add this turn's points to the permanent score
            scores[player_idx] += turn_score

            show_scores(scores)

            # Check if this player has won
            if scores[player_idx] >= max_score:
                print(
                    f"🏆 Player {player_idx + 1} wins "
                    f"with {scores[player_idx]} points!"
                )
                return


while True:
    play_game()

    again = input("\nPlay again? (y/n): ").lower()

    if again != "y":
        print("Thanks for playing! 🎲")
        break
