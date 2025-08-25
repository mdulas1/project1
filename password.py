'''
password = input("enter your password: ")

if "$" in password and len(password) >= 8:
    print("strong password")
elif len(password) >= 6:
    print("moderate password")
else:
    print("weak password")
'''
word = "maawiya"
for char in word:
    if word.count(char) == 1:
        print(char)


