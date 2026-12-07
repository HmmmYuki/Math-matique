from random import randint

liste = ["eleve1", "eleve2", "eleve3", "eleve4", "eleve5", "eleve6", "eleve7", "eleve8", "eleve9", "eleve10"]


for i in range (5):
    print("groupe", i)
    for w in range (2):
        r = randint(0, len(liste) - 1)
        print(liste[r])
        liste.pop(r)