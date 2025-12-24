import random
num = random.randint(10,20)
print("Guess a number between 10 to 20")

while True:
    guess= int(input("Enter your guess"))
    if num==guess:
        print("You win the game")
        print("The number was: ",num)
        break
    else:
        print("your guess is not right, Guess again")

a= random.random()
print(a)