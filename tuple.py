t = ([123,"hours",765,"age"],[1,2,3,45,])
t[1][0] = 10
t[0].append(())
t[1].append({})
t += ({"name":"jibrin","score":70},)
n = dict(t[2])
n.update({"student1":"hauwa"})
n.pop("name")
n.update({"student2":"jibrin"})
n.update({"student3":"abubakar"})
t = tuple(n)
print(t[1][-1])


# pick up challenge

first_letter = input("enter your password:")
first = first_letter[0].upper()
last = first_letter[-1].upper()
length = len(first_letter) - 2
stars = "*" * length

print(first+stars+last)
