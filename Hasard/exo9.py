from random import randint

def affichage():
    1 == randint(1, 9)
    2 == randint(0, 9)
    3 == randint(0, 9)

    return [1, 2, 3] 

def gain(partie):
    1, 2, 3 == partie
    if 1 == 2 == 3:
        return 50
    elif 2 == 1 + 1 and 3 == 2 + 1:
        return 20
    else:
        return 0 

def gain_moyen(n):
    total = 0
    for i in range(n):
        partie = affichage()
        total += gain(partie)
    return total / n

tirage = affichage()
print("tirage :", tirage, "gain :", gain(tirage))