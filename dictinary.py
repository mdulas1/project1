

contacts = {

        "jibrin":"08164913081",
        "tanimu":"08026581211",
        "oklo":"07060905057",
        "lucky":"09059207028",
        "john":"090376543785",
        "godiya":"08043854055",
        "yusuf":"090547845734",
        "Dorcas":"07055443675",
        "Aeron":"080545363536",
        "mimi":"070654354773"

        }

print(contacts)
'''
print(type(phone_contacts["jibrin"]))
print(type(+123))


list1 = [42, "hello", 3.14, True, None, [1, 2, 3], {"a": 1, "b": 2}]
print(list1[0:3])
print(list1[3:])
print(list1[:5])
print(list1[2:6])
print(list1[-3:])


list2 = ["apple", 10, False, [4, 5, 6], {"x": "y"}, 7.89, None]
print(list2)
print(list2[1:4])
print(list2[:2])
print(list2[3:])
print(list2[-4:-1])
print(list2[-2:])


list3 = [100, "banana", {"fruit": "mango"}, [9, 8, 7], True, 5.5, None, "end"]
print(list3[:4])
print(list3[4:])
print(list3[2:6])
print(list3[-5:])
print(list3[-7:-3])


list4 = [["nested", "list"], 25, None, {"key": "value"}, False, "string", 0.001]
print(list4[1:5])
print(list4[:3])
print(list4[3:])
list4[-4:]
list4[-6:-2]


list5 = [True, {"a": [1, 2]}, 50, "middle", 99.99, [10, 20, 30], None, "last"]
print(list5[:5])
print(list5[5:])
print(list5[2:7])
print(list5[-3:])
print(list5[-6:-1])

tuple1 = (42, "hello", 3.14, True, None, [1, 2, 3], {"a": 1, "b": 2})
print(tuple1[0:3])
print(tuple1[3:])
print(tuple1[:5])
print(tuple1[2:6])
print(tuple1[-3:])

tuple2 = ("apple", 10, False, [4, 5, 6], {"x": "y"}, 7.89, None)
print(tuple2[1:4])
print(tuple2[:2])
print(tuple2[3:])
print(tuple2[-4:-1])
print(tuple2[-2:])

tuple3 = (100, "banana", {"fruit": "mango"}, [9, 8, 7], True, 5.5, None, "end")
print(tuple3[:4])
print(tuple3[4:])
print(tuple3[2:6])
print(tuple3[-5:])
print(tuple3[-7:-3])

tuple4 = (["nested", "list"], 25, None, {"key": "value"}, False, "string", 0.001)
print(tuple4[1:5])
print(tuple4[:3])
print(tuple4[3:])
print(tuple4[-4:])
print(tuple4[-6:-2])


tuple5 = (True, {"a": [1, 2]}, 50, "middle", 99.99, [10, 20, 30], None, "last")
print(tuple5[:5])
print(tuple5[5:])
print(tuple5[2:7])
print(tuple5[-3:])
print(tuple5[-6:-1])



fruits = ["apple", "banana", "mango", "orange"]
fruits.append("grape")
fruits.insert(2,"cherry")
fruits.remove("banana")
fruits[2] = "watermelon"
new = ["pear",'kiwi']
fruits.extend(new)
print(fruits)


Add "grape" to the end of the list.,
Insert "cherry" at index 2.,
Remove "banana" from the list.,
Replace "orange" with "watermelon".,
Extend the list with ["pear", "kiwi"].,

data = [10, 20, 30, 40, 50]
data.append(60)
data.insert(1,15)
data.remove(data[0])
data[3] = 45
n = [70,80]
data.insert(2,n[0])
data.insert(4,n[1])
print(data)


Append 60 to the list.,
Insert 15 at index 1.,
Remove the first element from the list.,
Change the value at index 3 to 45.,
Add [70, 80] as separate elements to the list.,
[22:00]

colors = ("red", "blue", "green", "yellow")
new_colors = list(colors)
new_colors.append("purple")
new_colors[1] = "black"
colors = tuple(new_colors)
print(colors)



numbers = (1, 2, 3, 4, 5)
numbers += (6,7,8)
print(numbers[0:4])
new = list(numbers)
new.remove(3)
numbers = tuple(new)
print(numbers)

Concatenate it with another tuple (6, 7, 8).,
Slice the first four elements from the new tuple.,
Convert the tuple to a list and remove the value 3.,
Convert it back to a tuple.
'''
