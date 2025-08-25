while True:

    try:
        lucky_number = 10
        number = int(input("enter number"))
        if number < lucky_number:
            print("too low")
        elif number > lucky_number:
            print("too high")
        elif number == lucky_number:
            print("congratulation")
        else:
            print("invalid input")
    except ValueError:
        print("invalid input")
