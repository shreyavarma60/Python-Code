#Name = Shreya Varma
#Roll no. 51
#Branch= CSE
#exp 3.9

import random

number = random.randint(1, 10)

while True:
    guess = int(input("Guess the number (1-10): "))
    
    if guess == number:
        print("Correct! You win!")
        break
    elif guess < number:
        print("Too low!")
    else:
        print("Too high!")