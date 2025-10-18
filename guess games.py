tries = 0
guess = 0

while guess != 9 and tries < 5:
    guess = int(input("Guess the number:"))
    tries = tries + 1

if guess == 9:
    print("You win!")
else:
    print("You lose!")

print("Game over")
