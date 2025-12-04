#generate a random number
#loop
    #ask the user to make a guess
    #if not a valid number
    #   prin an error
    #if a nymber < guess
        #too low
    #if a number > guess
        #too high
    #else
        #print well done

import random

number_to_guess = random.randint(1,100)
while True:
    try:
        guess = int(input("gues a number between 1 and 100 "))
        if guess<number_to_guess:
            print('you guessed too low')
        elif guess>number_to_guess:
            print('you guessed too high')
        else:
            print('congratulation you guessed the number')
            break
    except ValueError:
        print('please provide a valid number')

