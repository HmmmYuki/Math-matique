from random import randint


def le_joueurA_gagne():
    nombre_de_lancers = 0
    six = False
    D = 0

    while D != 6 and nombre_de_lancers != 4:
        D = randint(1, 6)
        nombre_de_lancers = nombre_de_lancers + 1
        if D == 6:
            six = True

    if six == False:
        return True
    else:
        return False


def frequence_gain(n):
    compteur = 0
    for i in range(n):
        if le_joueurA_gagne() == True:
            compteur = compteur + 1
    return compteur / n


print("Fréquence de gain du joueur A :", frequence_gain(5000))