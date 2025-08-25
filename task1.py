from function import hello

name = input("enter your name: ")
print(name,hello)
word = input("write a word ")
for char in word:
    if word.count(char) == 1:
        print(char)

word = input("enter a word ")

is_palindrome = True
for i in range(len(word)):
    if word[i] != word[len(word) -1 -i]:
        is_palindrome = False
        break
    if is_palindrome:
        print("palindrome")
    else:
        print("not a palindrome")

number = 12356
num = str(number)
number = int(num[::-1])
print(type(number))

num = 12345

reverse = 0
while num != 0:

    digit = num % 10

    reverse = reverse * 10 + digit

    num = num // 10
print(reverse)

