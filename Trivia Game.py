# List of questions
# Store answers
# Randomly pick questions
# Ask the questions
# See if they are correct
# Keep track of score
# Tell the user their score

import random

questions = {
    "Wat is het keywoord om een functie te definiëren in Python?": "def",
    "Welk datatype wordt gebruikt om de waardes True en/of False in te bewaren?": "boolean",
    "Welk symbool wordt gebruikt om comments te kunnen plaatsen in Python?": "#",
    "Welke functie wordt gebruikt om input van de gebruiker te vragen?": "input()",
    "Met welk woord start je een for-loop in Python?": "for",
    "Wat is de output van Python voor 2 ** 3?": "8",
    "Welk keywoord wordt gebruikt om een module te importeren in Python?": "import",
    "Welke functie toont het aantal karakters in een string in the output?": "len()",
    "Wat is het resultaat van 10 // 3 in Python?": "3"
}

def python_trivia_game():
    questions_list = list(questions.keys())
    total_questions = 5
    score = 0

    selected_questions = random.sample(questions_list, total_questions)

    for idx, question in enumerate(selected_questions):
        print(f"{idx + 1}. {question}")
        user_answer = input("Your answer: ").lower().strip()
        correct_answer = questions[question]

        if user_answer == correct_answer.lower():
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong. The correct answer is: {correct_answer}.\n")
    print(f"Je score is: {score} van de {total_questions}")

python_trivia_game()