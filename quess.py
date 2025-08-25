import random
guess = random.randint(1,100)
while True:
    number = int(input("guess a number "))
    if number < guess:
        print("too low")
    elif number > guess:
        print("too high")
    elif number == guess:
        print("congrat")
    else:
        print("eyaa")

