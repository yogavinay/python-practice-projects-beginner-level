import random
print("hii , welcome to the numberguessing game the game with the system play for time pass and test your luck")

number_to_guess=random.randrange(100)
chances=7
guess_counter=0
while guess_counter < chances:
    guess_counter=+1
    my_guess=int(input('enter your guess'))
    if my_guess==number_to_guess:
        print(f"the number to guess is{ number_to_guess},and you found it correctin{guess_counter} of attemts")
        break
    elif guess_counter > chances and my_guess != number_to_guess:
        print(f"oops u can't find the numbe the num is {number_to_guess} .better luck next time")
    elif my_guess > number_to_guess:
        print("you guess high")
    elif my_guess < number_to_guess:
        print("you guess small") 


