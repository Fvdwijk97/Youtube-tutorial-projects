# List of questions
# Store answers
# Randomly pick questions
# Ask the questions
# See if they are correct
# Keep track of score
# Tell the user their score

import random
import requests

# API call
API_url = "https://opentdb.com/api.php?amount=10&category=17&difficulty=easy&type=multiple"
response = requests.get(API_url)
data = response.json()

# Score definieren
score = 0
total_questions = 0

# Loop door vragen
for item in data["results"]:
    question = item["question"]
    correct = item["correct_answer"]
    incorrect = item["incorrect_answers"]
    options = [correct] + incorrect
    random.shuffle(options)

    print(question)
    for idx, option in enumerate(options):
        print(f"{idx + 1}. {option}")
    user_answer = input("Wat is your answer?: ")
    if user_answer == correct:
        print("Correct!\n")
        score += 1
        total_questions += 1
    else:
        print(f"Incorrect, the correct answer is: {correct}\n")
        total_questions += 1

# Totale score berekenen
print(f"Your total score is: {score}/{total_questions}")


