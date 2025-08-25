import random
# cloth wearing system
print("=== 🧥🧥 MY DAILY CLOTHING SYSTEM 👔👔 ===")
print("  👔   👞  🧢  👖   🩳  🧳  👟  👞   🩴")
daily_cloth = {
        "monday":["Trouzer and T-shirt 👖👕","Full-Jamper","Jallabiya","Jassey and Trouzer","Half-Jamper","👔Coporet"],
        "tuesday":["Coporet 👔","Jallabiya👳","Jeans and T-Shirt 👖👕","Trouzer and Jassey","Half-Jamper","Full Jamper"],
        "wednesday":["Jallabiya 👳","Coporet👔","Jeans and Jassey","Half Jamper","Trouzer and T-shirt 👖👕","Full Jamper"],
        "thursday":["Jallabiya 👳","Coporet👔","Jeans and Jassey","Half Jamper","Trouzer and T-shirt👖👕","Full Jamper 👳"],
        "friday":["Trouzer and T-shirt👖👕","Full-Jamper","Jallabiya👳","Jassey and Trouzer","Half-Jamper","👔Coporet"],
        "saturday":["Coporet 👔","Jallabiya👳","Jeans and T-shirt👖👕","Trouzer and Jassey","Half-Jamper","Full Jamper"],
        "sunday":["Coporet 👔","Jallabiya 👳","Jeans and T-shirt","Trouzer and Jassey","Half-Jamper","Full Jamper"],}
day = input("Enter a day: ")

select = {
        "monday":random.choice(daily_cloth["monday"]),
        "tuesday":random.choice(daily_cloth["tuesday"]),
        "wednesday":random.choice(daily_cloth["wednesday"]),
        "thursday":random.choice(daily_cloth["thursday"]),
        "friday":random.choice(daily_cloth["friday"]),
        "saturday":random.choice(daily_cloth["saturday"]),
        "sunday":random.choice(daily_cloth["sunday"])
        }
if day == "monday":
    print(f"hello, welcome my boss today is {day} please wear {select["monday"]} thank you boss 🙏" )
elif day == "tuesday":
    print(f"hello, welcome my boss today is {day} please wear {select["tuesday"]} thank you boss 🙏")
elif day == "wednesday":
    print(f"hello, welcome my boss today is {day} please wear {select["wednesday"]} thank you boss 🙏")
elif day == "thursday":
    print(f"hello, welcome my boss today is {day} please wear {select["thursday"]} thank you boss 🙏")
elif day == "friday":
    print(f"hello, welcome my boss today is {day} please wear {select["friday"]} thank you boss 🙏")
elif day == "saturday":
    print(f"hello, welcome my boss today is {day} please wear {select["saturday"]} thank you boss 🙏")
elif day == "sunday":
    print(f"hello, welcome my boss today is {day} please wear {select["sunday"]} thank you boss 🙏")
else:
    print('invalid input')
