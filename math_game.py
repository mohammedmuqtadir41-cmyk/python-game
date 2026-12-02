
import random
import time

operators = ['+', '-', '*']
min_operand = 3
max_opearand = 12
total_quetions = 10

correct_answers = 0
wrong_answers = 0

def generate_problem():
    left = random.randint(min_operand, max_opearand)
    right = random.randint(min_operand, max_opearand)
    operator = random.choice(operators)

    expr = str(left) + ' ' + operator + ' ' + str(right)
    answer = eval(expr)
    return expr, answer

input("Press enter or any key to start the game ")
print("------------------------------------------")

start_time = time.time()

for i in range(total_quetions):
    expr, answer = generate_problem()

    while True:
        guess = input(
            "Problem #" + str(i + 1) + ':\n' + expr + ' = '
        )

        if guess == str(answer):
            print("Correct answer! ✅")
            correct_answers += 1
            break
        else:
            print("Incorrect answer! ❌ Try again.")
            wrong_answers += 1

end_time = time.time()
total_time = end_time - start_time

accuracy = (correct_answers / total_quetions) * 100

print("------------------------------------------")
print("🏁 GAME OVER!")
print("Nice work. You finished in", round(total_time, 2), "seconds")
print("Total questions:", total_quetions)
print("Correct answers:", correct_answers)
print("Wrong attempts:", wrong_answers)
print("Accuracy:", round(accuracy, 2), "%")

if wrong_answers == 0:
    print("🏆 Perfect run! No wrong attempts!")
elif wrong_answers <= 3:
    print("🔥 Great job! Keep it up!")
else:
    print("💪 Keep practicing. You'll get faster!")
