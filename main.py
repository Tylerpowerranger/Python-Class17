#Guess the number
import random
secret=random.randint(1,20)
guesses=5
while guesses>0:
    guess=int(input("guess a number between 1 and 20:"))
    if guess==secret:
        print("Correct answer")
        break
    elif guess<secret:
        print("Too small")
    else:
        print("Too big")
    guesses-=1
if guesses==0:
    print("Out of guesses!the number was:",secret)
