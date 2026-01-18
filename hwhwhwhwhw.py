import random
while True:
    user_actions =input("Please enter your choice(rock,paper,scissors)")
    possible_action= ["rock","paper","scissors"]

    computer_action=random.choice(possible_action)
    print(f"\nYou chose {user_actions} and computer chose {computer_action}\n")

    if user_actions==computer_action:
        print(f"Thats a tie both players have chosen{user_actions} Its no win")
    elif user_actions=="rock":
        if computer_action=="scissors":
            print("Rock hits scissors and it breaks so you win")
        else:
            print("Paper covers rock !! You win")
    elif user_actions=="Scissors":
        if computer_action=="paper":
            print("Scissors cuts paper You Win")
        else:
            print("Rock hits scissors You lose😆😆😆😆😆")
    elif user_actions=="Paper":
        if computer_action=="Scissors":
            print("You lose as scissors cuts paper")
        else:
            print("You won as paper covers rock")
    play_again=input("Enter do u want to play agian or not(YES OR NO)")
    if play_again!="yes":
        break
