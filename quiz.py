questions = [
    {
        "question": "What is the capital of France?",
        "options": ["A. Paris", "B. London", "C. Rome"],
        "answer": "A"
    },
    {
        "question": "Which language runs in a browser?",
        "options": ["A. Python", "B. Java", "C. JavaScript"],
        "answer": "C"
    },
    {
        "question": "What does CPU stand for?",
        "options": ["A. Central Processing Unit", "B. Computer Power Unit", "C. Control Program Unit"],
        "answer": "A"
    }
]

score = 0

for q in questions:
    print(q["question"])
    for opt in q["options"]:
        print(opt)
    user_answer = input("Your answer: ").upper()

    if user_answer == q["answer"]:
        score += 1
        print("Correct\n")
    else:
        print("Wrong\n")

print(f"Final Score: {score}/{len(questions)}")
