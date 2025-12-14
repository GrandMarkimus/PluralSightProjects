import random

userChoice = ""
computerChoice = random.randint(1,3)
print(str(computerChoice))

while(userChoice!="rock" and userChoice!="paper" and userChoice!="scissors"):
    userChoice = input("rock, paper, or scissors?")

if(userChoice=="rock"):
    match computerChoice:
        case 1:
            print("Tie")
        case 2:
            print("You lose")
        case 3:
            print("You win")
if(userChoice=="paper"):
    match computerChoice:
        case 1:
            print("You win")
        case 2:
            print("Tie")
        case 3:
            print("You lose")
if(userChoice=="scissors"):
    match computerChoice:
        case 1:
            print("You lose")
        case 2:
            print("You win")
        case 3:
            print("Tie")
