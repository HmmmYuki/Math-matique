from random import random
for i in range(100):
    r = random()
    if r <= 0.1123:
        de = 5
    elif r <= 0.1252:
        de = 1
    elif r <= 0.1309:
        de = 2
    elif r <= 0.1987:
        de = 4
    elif r <= 0.2157:
        de = 5
    elif r <= 0.2172:
        de = 6

print (de)