import random
# Food Suggestion  Application
day = input("enter today name: ")
days = ("monday","tuesday","wednesday","thursday","friday","saturday","sunday")
if day not in days:
    print("invalid input")
    exit()
else:
    print(f"today is {day} you are expected to eat those food")

daily_food = {
        "Breakfast":["Kunu","Tea and Bread","Masa and Danwake","Danwake"],
        "Lunch":["White-Rice","Rice/Beans","Sphagatti/Beans","Beans","Maccoroni","Maccoroni/Beans","Yam/Beans","Gwote","Danbu",'Danwake'],
        "Dinner":["Tuwu","Rice/Beans","White/Rice","Rice/Beans","Sphagatti","Sphagatti/Rice","Yam/Beans"],
        "Snack":['Banana','Orange','Apple','Water-Melon','mango','Pear'],
        "soft drink":["coco cola","nutric milk","peach","kunun aya","fura da nono",'zobo']
        }
select_food = {"Breakfast":random.choice(daily_food["Breakfast"]),
               "Lunch":random.choice(daily_food["Lunch"]),
               "Dinner":random.choice(daily_food["Dinner"]),
               "Snack":random.choice(daily_food["Snack"]),
               "soft drink":random.choice(daily_food["soft drink"])
               }
print(select_food)
