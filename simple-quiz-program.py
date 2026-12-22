"""
Simple Quiz Program (Python)
To run:  python quiz.py
"""

import random

# Each question: (question, [options], number of the correct option)
QUESTIONS = [
    ("What is the capital of Pakistan?",
     ["Karachi", "Lahore", "Islamabad", "Peshawar"], 3),
    ("Who created Python?",
     ["James Gosling", "Guido van Rossum", "Dennis Ritchie", "Bjarne Stroustrup"], 2),
    ("What is 2 + 2 * 3?",
     ["8", "12", "10", "6"], 1),
    ("Which brackets are used to create a list in Python?",
     ["()", "{}", "[]", "<>"], 3),
    ("Which is the largest planet in our solar system?",
     ["Earth", "Jupiter", "Mars", "Saturn"], 2),
    ("What does HTML stand for?",
     ["Hyper Text Markup Language", "High Text Machine Language",
      "Hyper Tool Multi Language", "None of these"], 1),
    ("Which function is used to display output in Python?",
     ["echo()", "print()", "show()", "write()"], 2),
]


def ask_question(number, question, options, correct):
    """Asks one question and returns True if the answer is correct."""
    print(f"\nQuestion {number}: {question}")
    for i, option in enumerate(options, start=1):
        print(f"  {i}. {option}")

    # Keep asking until the user enters a valid option number
    while True:
        answer = input("Your answer (enter a number): ").strip()
        if answer.isdigit() and 1 <= int(answer) <= len(options):
            break
        print(f"Invalid input! Please enter a number between 1 and {len(options)}.")

    if int(answer) == correct:
        print("✅ Correct!")
        return True

    print(f"❌ Wrong! The correct answer is: {correct}. {options[correct - 1]}")
    return False


def show_result(score, total):
    """Shows the final result."""
    percentage = (score / total) * 100
    print("\n" + "=" * 35)
    print(f"Your score: {score}/{total}  ({percentage:.0f}%)")

    if percentage == 100:
        print("Excellent! Perfect score! 🏆")
    elif percentage >= 70:
        print("Great job! 👍")
    elif percentage >= 40:
        print("Not bad, keep practicing.")
    else:
        print("Try again, you can do better! 💪")
    print("=" * 35)


def play_quiz():
    name = input("Enter your name: ").strip() or "Player"
    print(f"\nWelcome, {name}! Let's start the quiz.")

    questions = QUESTIONS[:]
    random.shuffle(questions)  # questions come in a different order each time

    score = 0
    for number, (question, options, correct) in enumerate(questions, start=1):
        if ask_question(number, question, options, correct):
            score += 1

    show_result(score, len(questions))


def main():
    while True:
        play_quiz()
        again = input("\nDo you want to play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing! Goodbye 👋")
            break


if __name__ == "__main__":
    main()