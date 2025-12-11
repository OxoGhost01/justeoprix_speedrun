import random

done = False
tried = 0
number = random.randint(0, 100000000)

while not done:
    try :
        guess = int(input("ENTRE UN NOMBRE > "))
    except ValueError:
        print("J'AI DIT UN NOMBRE ! ")
    tried += 1
    if guess == number:
        print("T PAS SI NUL AU FINAL !")
        done = True
    elif guess > number:
        print("NAN C TROP GRAND")
    elif guess < number:
        print("NAN C TROP PETIT")