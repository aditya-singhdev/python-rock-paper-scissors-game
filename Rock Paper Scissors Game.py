import random

game = ("rock", "paper", "scissors")
running = True
played = 0
tie = 0
wins = 0
loses = 0
while running:
    player = None
    computer = random.choice(game)
    while player not in game:
        player = input("Choose between 'rock', 'paper', 'scissors': ").lower()
        print(f"Player:{player}")
        print(f"Computer:{computer}")
        if player not in game:
            print(f"{player} is not a valid option!")
            print("Choose between 'rock', 'paper', 'scissors'")
        else:
            played += 1
    if player == computer:
        print("It's a draw!")
        tie += 1
    elif player == "rock" and computer == "scissors":
        print("You win!")
        wins += 1
    elif player == "paper" and computer == "rock":
        print("You win!")
        wins += 1
    elif player == "scissors" and computer == "paper":
        print("You win!")
        wins += 1
    else:
        print("You lose!")
        loses += 1

    if not input("Do you want to play again? (y/n): ").lower() == "y":
        running = False

print("Thanks for playing!")
print(f"You have played {played} times!")
print(f"You had won {wins} times!")
print(f"You had lost {loses} times!")
print(f"You had a tie {tie} times!")