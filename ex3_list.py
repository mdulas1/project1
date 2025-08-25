'''
noise_makers = []
print(noise_makers,len(noise_makers))
noise_makers.append("Dorcas")
noise_makers.append("Bethel")
print(noise_makers)

colors = ["blue","black","white","red","yellow","green"]
print(colors,len(colors))
colors.pop()
colors.append("blue")
colors.insert(1,"orange")
colors.insert(10, "violence")
fruits = ["orange","mango","apple","pear"]
fruits[1] = "grapes"
print(fruits)
fruits[0],fruits[-1] = fruits[-1],fruits[0]
fruits[0],fruits[-1] = "pear","oranges"
print(fruits[0:3])

a = [1,2,3,[4,5,[6,7,[8],9]]]
print(a[3][2][2][0])
print(a[3][2][3])
print(len(a)-1)

y =[1,2,['yusuf',False,"9"]]
y[2][2]  = int(y[2][2]) + 5
y[2][2] = str(y[2][2])

scores = ()
a = (1)
b = (1,)
c = 1,
print(c,type(c))
print(b,type(b))
print(a,type(a))
print(scores,type(scores))
'''
student_record = []
students = ("aisha","jibrin","amina")
scores = (80,60,64)
new_record = dict(zip(students,scores))
new_record["aisha"],new_record["amina"],new_record["jibrin"] = new_record["amina"],new_record["aisha"],new_record["amina"]
new_record["aisha"] -= 4
new_record["amina"] -= 10
new_record["jibrin"] += 10
new_record["james"] = 40
new_record["james"] += 10
new_record.pop("aisha")
new_record["jibrin"] -= 15
new_record["amina"] -= 10
student_record.append(students)
student_record.append(scores)
student_record.append(new_record)
print(student_record)


'''
#noise_makers2[0] = "k"
noise_makers = list(noise_makers2)
noise_makers[0] = "TG"
noise_makers2 = tuple(noise_makers)
a,b, *c = noise_makers2
*kingpin, others = noise_makers2
print(kingpin)
print(others)
'''


