# Simple python quiz game

questions = {
    "What is the capital of America? " : "washington",
    "What is the capital of England? ": "london",
    "What is the capital of France? ": "paris",
}

score = 0

for question in questions:
    answer = input(question).lower()

    if answer == questions[question]:
        print("Correct!")
        score += 1
    else:
        print("Incorrect!")

print(f"You got {score} out of {len(questions)}")
