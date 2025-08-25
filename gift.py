import random


gift = {"ball":"⚽","niddle":"🪡","trumpet":"🎺"}

choices = ("ball","niddle","trumpet")
while True:
    user_choice = input("select your options (ball,niddle,trumpet)\n")

    if user_choice.lower() not in choices:
        print("invalid input ")
        continue

        
    computer_choice = random.choice(choices)

    if user_choice == computer_choice:
        print("tie")
    elif (user_choice == "ball" and computer_choice == "niddle") or\
         (user_choice == "niddle" and computer_choice == "trumpet") or\
         (user_choice == "ball" and computer_choice == "trumpet") or\
         (user_choice == "trumpet" and computer_choice == "ball"):
             print("win🥇")
    else:
            print("loss🍬")
    print(f"user_choice is {gift[user_choice]}")
    print(f"computer_choice is {gift[computer_choice]}")

    should_continue = input("(y/n)\n")

    if should_continue.lower() == "n":
        break


