
#Coded without AI

import random
import sys

print("Chose your difficulty")
print("Select [1] for easy mode: random number 1-50, 10 attempts")
print("Select [2] for regular mode: random number 1-100, 8 attempts")
print("Select [3] for hard mode: random number 1-100, 5 attempts")

difficulty = int (input("Enter your choice: "))

if(difficulty==1):
    m=50
    attempts=10
    secret=random.randint(1,m)
    print("Chose a number in 1-50")
elif(difficulty==2):
    m=100
    attempts=8
    secret=random.randint(1,m)
    print("Chose a number in 1-100")
elif(difficulty==3):
    m=100
    attempts=5
    secret=random.randint(1,m)
    print("Chose a number in 1-100")
else:
    print("This difficulty don't exist")
    sys.exit(0)
    
for i in range(attempts):
    guess = int(input("Enter your guess: "))
    if guess == secret:
        print("You win!")
        sys.exit(0)
    elif guess < secret:
        print("Too low")
    else:
        print("Too high")
print("You lose!")
sys.exit(1)