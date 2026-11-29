"""
WORKFLOW OF PROJECT:
1-Input from user(Rock, paper, scissors)
2-Computer choice(Computer will choose randomly not conditionally)
3-Result print 

Cases:
A- Rock
Rock - Rock = Tie
Rock - Paper = Paper Wins
Rock - Scissors = Rock Wins

B- Paper
Paper - Paper = Tie
Paper - Rock = Paper Wins
Paper - Scissors = Scissors Wins

C- Scissors
Scissors - Scissors = Tie
Scissors - Rock = Rock Wins
Scissors - Paper = Scissors Wins




"""

import random
item_list = ["Rock", "Paper", "Scissors"]
user_choice = input("Enter your move (Rock, Paper, Scissors): ") .capitalize()
computer_choice = random.choice(item_list)

print(f"User chose: {user_choice}")
print(f"Computer chose: {computer_choice}")

if user_choice == computer_choice:
    print("It's a tie!")

elif user_choice == "Rock":
    if computer_choice == "Paper":
        print("Paper cover Rock = Computer wins!")
    else:
        print("Rock smashes Scissors = User wins!")

elif user_choice == "Paper":
    if computer_choice == "Scissors":
        print("Scissors cut Paper , Computer wins!")
    else:
        print("Paper cover Rock , User wins!")

elif user_choice == "Scissors":
    if computer_choice == "Paper":
        print("Scissors cut Paper , Computer wins!")
    else:
        print("Rock smashes Scissors , User wins!")
        