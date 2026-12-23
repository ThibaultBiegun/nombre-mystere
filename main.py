import random

secret = random.randint(1,100)
proposition = int(input("Ton nombre (1 à 100) : "))

if proposition == secret:
    print("gagné")
else :
    print("perdu, c'était",secret)