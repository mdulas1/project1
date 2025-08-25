'''
num = 1.
print(num)
num = num + 1
print(num)
num = num + 1
print(num)
num = num + 1
print(num)

firstname = "jibrin"
print(firstname)
lastname = "tanimu"
print(lastname)
age = 12
print(age)
is_married = False
print(is_married)
height = 69.0
print(type(height))

print(type(1))
print(type(1.))
print(type(False))
print(type(True))
print(type("m"))

true = True
print(type(true))
int = "False"
float = "True"
str = "abc"
bool = 2345

a = 1
b = 2
c = a
c = 4
print(id(a))
print(id(b))
print(id(c))
print(id(c))
              
m = "M"
n = "n"
d = "m"
print(id(m))
print(id(d))
print( m == d)
d = -1
e = -2
print(d//e)

name = "python programming language"
print(name[7:-9])
print(name[:6])
print(name[-8:])
print(f"my name is jibrin i am a  passonate software engineer with the experience of  {name[:6]} {name[7:-9]} {name[-8:]}")

string = input("enter two number string to calculate as number")
cal = eval(string)
print(cal)

while True:

    record = []
    name = input("enter your name:")
    score = input("enter your score:")
    mat_no = input("enter your mat_no:")
    level = input("enter your level:")
    course_title = input("enter course_title")
    course_code = input("enter course_code")

    database = {
        "name":name,
        "score":score,
        "mat_no":mat_no,
        "level":level,
        "course_title":course_title,
        "course_code":course_code
        }
    record.append(database)
    print(database)
    print(record)
    should_continue = input("y/n")
    if should_continue == "n":
        break
'''

