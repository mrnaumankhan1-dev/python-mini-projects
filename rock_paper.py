import random

choices = ["rock","paper","scissors"]

user_choise = input("Enter your choise rock, paper, scissoe: ").lower()

if user_choise not in choices:
    print("Invalid choice please! choose rock, paper, scissoe")
else:

    computer_choise = random.choice(choices)
    print("You chose", user_choise)
    print("Computer chose", computer_choise)

if user_choise == computer_choise:
    print("It's a tie!")

elif user_choise == "rock" and computer_choise == "scissors":
    print("🎉 You win!")

elif user_choise == "scissor" and computer_choise == "paper":
    print("🎉 You win!")

elif user_choise == "paper" and computer_choise == "rock":
    print("🎉 You win!")

else:
    print("Computer wins!")


