import random

print("welcome to guess the number game")

secret_number=random.randint(1, 100) 
guess_user= None

while guess_user!=secret_number:
    guess_user =int(input("Guess a number between 1 to 100: "))

    if guess_user< secret_number:
        print("too low try again")
    elif guess_user > secret_number:
        print("too high try again")
    else:
        print("correct the number was", secret_number)