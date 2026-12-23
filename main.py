import random

secret = random.randint(1,100)
proposition = 0
essais = 0
while proposition != secret:
    try : 
        proposition = int(input("ton nombre (1 à 100) :"))
    except ValueError :
        print("Il faut écrire un nombre entier")
        continue
    essais = essais + 1
    if proposition < secret :
        print("C'est plus")
    elif proposition > secret:
        print("C'est moins")

print("Gagné en", essais, "essais")
