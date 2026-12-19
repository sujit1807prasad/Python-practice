questions = [
    {
        "question": "Who is known as the King of Cricket?",
        "options": [
            "A. Rohit Sharma",
            "B. Virat Kohli",
            "C. MS Dhoni",
            "D. Sachin Tendulkar"
        ],
        "answer": "B"
    },
    {
        "question": "Which country won the ICC Cricket World Cup 2023?",
        "options": [
            "A. India",
            "B. England",
            "C. Australia",
            "D. New Zealand"
        ],
        "answer": "C"
    },
    {
        "question": "Who is known as Captain Cool?",
        "options": [
            "A. Virat Kohli",
            "B. MS Dhoni",
            "C. Rohit Sharma",
            "D. Sourav Ganguly"
        ],
        "answer": "B"
    },
    {
        "question": "How many players are there in a cricket team?",
        "options": [
            "A. 9",
            "B. 10",
            "C. 11",
            "D. 12"
        ],
        "answer": "C"
    },
    {
        "question": "How many balls are there in one over?",
        "options": [
            "A. 4",
            "B. 5",
            "C. 6",
            "D. 8"
        ],
        "answer": "C"
    },
    {
        "question": "Who is known as the God of Cricket?",
        "options": [
            "A. Sachin Tendulkar",
            "B. Virat Kohli",
            "C. Kapil Dev",
            "D. Rahul Dravid"
        ],
        "answer": "A"
    },
    {
        "question": "Which IPL team is known as CSK?",
        "options": [
            "A. Mumbai Indians",
            "B. Chennai Super Kings",
            "C. Royal Challengers Bengaluru",
            "D. Kolkata Knight Riders"
        ],
        "answer": "B"
    },
    {
        "question": "What is the maximum number of runs scored from a single ball without overthrows?",
        "options": [
            "A. 4",
            "B. 5",
            "C. 6",
            "D. 7"
        ],
        "answer": "C"
    },
    {
        "question": "Which Indian cricketer is famous for the helicopter shot?",
        "options": [
            "A. Rohit Sharma",
            "B. MS Dhoni",
            "C. Yuvraj Singh",
            "D. Shikhar Dhawan"
        ],
        "answer": "B"
    },
    {
        "question": "What does LBW stand for?",
        "options": [
            "A. Leg Before Wicket",
            "B. Long Ball Wicket",
            "C. Left Bat Wicket",
            "D. Leg Behind Wicket"
        ],
        "answer": "A"
    }
]

score = 0
total = len(questions)

print("\n===== CRICKET KNOWLEDGE QUIZ =====")
print("Choose the correct option (A/B/C/D)")
print("-----------------------------------")

for i, q in enumerate(questions, 1):

    print(f"\nQ{i}. {q['question']}")

    for option in q['options']:
        print(option)

    user_ans = input("Enter your answer: ").upper()

    if user_ans == q["answer"]:
        print("Correct! 🏏")
        score += 1
    else:
        print(f"Wrong! Correct answer is {q['answer']}")

percentage = (score / total) * 100

print("\n===== QUIZ COMPLETED =====")
print(f"Your Score: {score} out of {total}")
print(f"Percentage: {percentage:.2f}%")

if percentage >= 80:
    print("Excellent! You are a Cricket Champion!")
elif percentage >= 50:
    print("Good job! Keep learning cricket!")
else:
    print("Keep practicing! Better luck next time!")