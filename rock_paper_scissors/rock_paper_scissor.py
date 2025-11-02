import random
def rock_paper_scissor():
    guess = random.choice(["rock", "paper", "scissor"])
    pattern = input("rock, paper, or scissor: ")
    
    if guess == pattern or pattern == guess:
        print("you draw")
    else:
        if guess == "rock" and pattern == "paper":
            print("you won")
        elif guess == "rock" and pattern == "scissor":
            print("you lose")
        elif guess == "paper" and pattern == "scissor":
            print("you won")
        elif guess == "scissor" and pattern == "paper":
            print("you lose")
        elif guess == "scissor" and pattern == "rock":
            print("you won")
        elif guess == "paper" and pattern == "rock":
            print("you lose")
            
rock_paper_scissor()