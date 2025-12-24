import random
while True:
    user= input("Enter anything of ur choice Rock,Paper or Scissors")
    comp= random.choice(["Rock", "Paper", "Scissors"])

    if user==comp:
        print("Its a tie")
    elif user=="Rock":
        if comp=="Paper":
            print("Machine beats you, paper covers the rock")
        else:
            print("You win, rock smashes scissor")
    elif user=="Paper":
        if comp=="Scissors":
            print("Machine beats you, scissor cuts paper")
        else:
            print("You win, paper covers the rock")
    elif user=="Scissors":
        if comp=="Paper":
            print("You win, scissors cuts paper")
        else:
            print("Machine beats you, rock beats scissors")
    else:
        print("Invalid input")
    play_again= input("Do you want to play again (y/n)")
    if play_again !="y":
        break

