import random
while True:
    user_action=input("Enter a choice (rock,paper,scissors): ").lower().strip()
    possible_action=["rock","paper","scissors"]
    computer_action=random.choice(possible_action)
    print(f"You chose {user_action}, the computer chose {computer_action}")
    
    if user_action==computer_action:
        print(f"Both player selected {user_action}. It's a tie!")
    elif user_action=="rock":
        if computer_action=="scissors":
            print("Rock smashes scissors. You won!")
        else:
            print("Paper covers rock. You lost!")

    elif user_action=="paper":
        if computer_action=="rock":
            print("Paper covers rock. You won!")
        else:
            print("Scissors cuts paper. You lost!")

    elif user_action=="scissors":
        if computer_action=="paper":
            print("Scissors cuts paper. You won!")
        else:
            print("Rock smashes scissors. You lost!")
    
    play=input("Play again?(y/n): ").lower().strip()
    if play!="y":
        break