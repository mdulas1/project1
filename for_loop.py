fruits = ["banana","apple","orange","kiwi","apple","grapes","banana",]
print(fruits.count("banana"))
print(fruits.count("tangerine"))
print(fruits.count("kiwi"))
fruits.append("water-melon")
fruits.insert(0,"sweet-melon")
fruits[-5],fruits[0] = fruits[0],fruits[-5]
fruits.remove("apple")
fruits.reverse()
fruits.pop()
life = ["regret", "stress","money","health"]
condition = ["happiness","peace",'love']
situation = [0,0,">= needs","good"]
style = ["yes","yes","yes"]
life = dict(zip(life,situation))
condition = dict(zip(condition,style))
print(life)
print(condition)

from collections import deque

queque = deque(["banana","kiki","tangerine","orange","water-melon"])
queque.append("banana")
queque.append("orange")
queque.append("guaver")
queque.append("pear")
print(queque)
queque.popleft()
queque.pop()
import math


# calculate the area of a circle
radius = float(input("enter the radius of a circle"))
area = (math.pi * radius**2)
print(area)

# calculate the area of a triangle

height = float(input("enter the height:"))
base = float(input("enter the base:"))
area = (height * base * 0.5)
print(area)

