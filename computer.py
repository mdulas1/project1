# question and answer using conditional statement
print("**** welcome to CBT questions & answers ****")
name = input("enter your name: ").lower()
start = input("enter password: ").lower()
code = "CBTtest"
if start  != code.lower():
    exit()
score = 0
fail = 0
question = input("what is a 'CPU' stand for: ").lower()

if question == "central processing unit":
    print("correct")
    score += 1
else:
    print("incorrect")
    fail -= 1
question = input("what is RAM stand for: ").lower()
if question == "random access memory":
    print("correct")
    score += 1
else:
    print("incorrect")
    fail -= 1
question = input("what is a ROM stand for: ").lower()
if question == "read only memory":
    print("correct")
    score += 1
else:
    print("incorrect")
    fail -= 1
question = input("what is a CLI stand for: ").lower()
if question == "command line interface":
    print("correct")
    score += 1
else:
    print("incorrect")
    fail -= 1
question = input("what is a GUI stand for: ").lower()
if question == "graphic user interface":
    print("correct")
    score += 1
else:
    print("incorrect")
    fail -= 1
question = input("what is a IP stand for: ").lower()
if question == "internet protocol":
    print("correct")
    score += 1
else:
    print("incorrect")
    fail -= 1
question = input("what is HTML stand for: ").lower()
if question == "hyper text makup language":
    print("correct")
    score +=1
else:
    print("incorrect")
    fail -= 1
print(f"congratulation {name} your total score is {score}")
print(f"{name} you fail {abs(fail)}")


# question and answer using for loop and if statement
name = input("enter your name: ")
reg_no = "cbttest"
registration = input("enter your reg_no: ")
if registration != reg_no:
    exit()

print("===== welcome to CBT-TEST =====")
question_answer = (
        {"question":"computer is an electronic device ---","answer":"machine"},
        {"question":"--- is a step by step to solve a problem","answer":"algorithm"},
        {"question":"--- is a storage location in programming","answer":"variable"},
        {"question":"CPU stand for","answer":"central processing unit"}
        )
score = 0
fail = 0
for question in question_answer:
    answer = input(question["question"] + " ")
    if answer == question["answer"]:
        print("correct")
        score += 1
    else:
        print("incorrect")
        fail -= 1
print(f"your total score is {score} out of {len(question_answer)} questions")
print(f"you fail {abs(fail)} out of {len(question_answer)} questions") 
