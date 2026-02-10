import random



def python_trivia_game():
    questions = {
    "how many days in a week?": "7",
    "how many days in a month?": "31",
    "how many days in a year?": "365"
   }

    questions_list = list(questions.keys())
    total_questions = 3
    score = 0

    selected_questions = random.sample(questions_list, total_questions)

    for idx,q in enumerate(selected_questions):
        print(f" {idx + 1}: {q}")
        user_answer = input("Your answer: ").lower()

        correct_answer = questions[q]
        if user_answer == correct_answer.lower().strip():
            print("correct!\n")
            score +=1
        else:
            print(f"Wrong! the correct answer is: {correct_answer}.\n")
    print(f"Game Over! Your final score is: {score}/{total_questions}")

python_trivia_game()

