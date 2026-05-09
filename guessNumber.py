import random

jackpot = random.randint(1,100)

guess= int(input("Guess Number"))

counter=1
while guess!=jackpot:
    if guess<jackpot:
        print("Wrong Guess! Guess Higher")
    else:
        print("Wrong Guess! Guess Lower")
    guess= int(input("Guess Number"))
    counter+=1

print("Correct Guess in attempts",counter)