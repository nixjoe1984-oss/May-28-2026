import random
playing=True
num=str(random.randint(0,9))
print("I will generate a number from 0-9.")
print("The game will end when you guess the generated number.")
while playing:
    guess=input("Enter a number from 0-9 to guess if you are right: ")
    if guess==num:
        print("Good job. You won, the number was,",num)
        break
    else:
        print("You were wrong try again")