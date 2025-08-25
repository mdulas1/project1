import random
guess_number = random.randint(1,100)
count = 0
while True:
    number = int(input("guess a number here:"))
    count += 1
    if number == guess_number:
        print("congratulation")
        break
    elif number > guess_number:
        print("too high")
    elif number < guess_number:
        print("too low")
    else:
        print("invalid input")
        continue

print(f"you guess in {count} times")
