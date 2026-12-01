pwd = input("Enter your master passwords here: ")

def view() :
    with open('password.txt' , 'r') as f :
        for line in f.readlines():
            print(line.rstrip())


def add():
    name = input('Account Name:')
    password = input('Password: ')

    with open('password.txt', 'a') as f:
        f.write(name + "|" + password + "\n")

while True :
    mode = input('Would you like to see your saved password or add a new password? (view/add) or press q to exit: ')
    if mode == "q" :
        break
    elif mode == "view" :
        view()

    elif mode == "add":
        add()

    else :
        print("Invalid mode")
        continue