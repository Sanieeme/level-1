import random
def number_guessing_game():
    guess = random.randint(1, 50)
    while True:
        num = int(input("enter your guess: "))
        if num < guess:
            print("number too low")
        elif num > guess:
            print("number too high")
        else:
            print("just right")
            break
            
number_guessing_game()