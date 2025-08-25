questions_and_answers = (
    {"question": "What is 2 + 2?", "answer": "4"},
    {"question": "what is 4 * 4?", "answer":"16"},
    {"question":"tuple + tuple","answer":"tuple"},
    {"question": "who is the presedent of nigeria", "answer": "BOLA AHMED TINUBU"},
    {"question": "--- is a memory location", "answer": "variable"},
    {"question": "who created python programming language","answer":"Guido van Rossum"},
    {"question": "A programming language is a formal language consisting of a set of instructions used to communicate with a computer and direct its actions","answer":"True"},
    {"question": "Algorithms is a step by step for solving a problem","answer":"true"}
    )

score = 0

for test in questions_and_answers:
    user_answer = input(test["question"] + " ")
    if user_answer.lower() == test["answer"].lower():
        print("Correct!")
        score += 1
    else:
        print(f"Incorrect. The correct answer was {test['answer']}.")

print(f"\nYou scored {score} out of {len(questions_and_answers)}.")
