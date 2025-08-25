# Question and answer part
questions = (

        {"question":"what is science","answer":"science is a study of nature"},
        {"question":"what is biology","answer":"biology is a study of life"},
        {"question":"what is mathematics","answer":"mathematics is a study of numbers"},
        {"question":"what is physics","answer":"physics is a study of energy"},
        {"question":"what is chemistry","answer":"chemistry is a study of chemical"},
        {"question":"what is english language","answer":"english is a study of language"},
        {"question":"what is matter","answer":"matter is the study of everything"},


        )

#Execution part of the question and answer using for loop
for exam in questions:
    user_answer = input(exam["question"] + " ")
    if user_answer == exam["answer"]:
        print("correct")
    else:
        print("incorrect")

