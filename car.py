'''
cart = {} 
dan = cart
dre = cart
jibrin = cart
dan.update({"dan":["three_pick_milk","indomie","pencil"]})
dre.update({"dre":["one_cabin_biscuit","book","chocolet"]})
jibrin.update({"jibrin":["two_coca_cola","laptop","sugar"]})
dan.clear()
print(cart)

students = ["TK","TG","Bethel",'Dre',"Dan","Ben"]
print("tK" in students)
contact = {
        "dorcas":"0703",
        "Aaron":"0804",
        "ben":"0914"
        }
print("jibrin" not in contact)
'''
#print( False or True and False or True or not False and not False)
print(  False and not True)
#print(not not not  not True)

'''
lucky_no = 7
if lucky_no == 7:
    print("lucky")
elif lucky_no > 7 and lucky_no <= 10:
    print("almost lucky")
elif lucky_no > 0 and lucky_no < 7:
    print("slighly lucky")
else:
    print("ozoor")


temp = 70
result = []
if temp < 15:
    wheather = "cold"
elif temp == 25:
    wheather = "warm"
else:
    wheather = "hot"

result.append(wheather)
print(result)
'''


car = {}
music = ["chris_brown_momam","awilo_zolazo","nuhu_danhausa_kano"]
music.append("bona_boy_laho")
music.append("ezera_nasiya")
car.update({"jibrin":music[0]})
car.update({"Dan":music[3]})
car.update({"Ben":music[1:5]})
print(car)
