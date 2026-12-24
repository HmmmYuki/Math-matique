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
        print("Le joueur A a gagné")
    else:
        print("La banque a gagné")


le_joueurA_gagne()