import random
diagonal_sourad = [
    [(0,0), (1,1), (2,2)],
    [(2,0), (1,1), (0,2)]
]
def Doplneni_dvou(hraci_pole, robot, oponent):
    #řádky
    for y in range(3):
        if hraci_pole[y].count("("+robot+")") == 2:
            x = 0
            for z in hraci_pole[y]:

                if z == "()":
                    return x, y
                x = x + 1
    #sloupce
    for x in range(3):
        z = 0
        for y in range(3):
            if hraci_pole[y][x] == "("+robot+")":
                z = z +1
        if z == 2:
            for y in range(3):
                if hraci_pole[y][x] == "()":
                    return x, y

    #diagonal
    for c in range(2):
        z = 0
        for y, x in diagonal_sourad[c]:

            if hraci_pole[y][x] == ("("+robot+")"):
                z = z+1
        if z == 2:
            for y, x in diagonal_sourad[c]:
                if hraci_pole[y][x] == "()":
                    return x, y
    return None, None
def Zablokovani_dvou(hraci_pole, robot, oponent):
    #řádky
    for y in range(3):
        if hraci_pole[y].count("("+oponent+")") == 2:
            x = 0
            for z in hraci_pole[y]:

                if z == "()":
                    return x, y
                x = x + 1
    #sloupce
    for x in range(3):
        z = 0
        for y in range(3):
            if hraci_pole[y][x] == "("+oponent+")":
                z = z +1
        if z == 2:
            for y in range(3):
                if hraci_pole[y][x] == "()":
                    return x, y
    #diagonal
    for c in range(2):
        z = 0
        for y, x in diagonal_sourad[c]:
            if hraci_pole[y][x] == ("("+oponent+")"):
                z = z+1
        if z == 2:
            for y, x in diagonal_sourad[c]:
                if hraci_pole[y][x] == "()":
                    return x, y
    return None, None
def Prostredek(hraci_pole):
    if hraci_pole[1][1] == "()":
        return 1, 1
    else:
        return None, None
def Obehrani_1(hraci_pole, robot, oponent):
    if hraci_pole[1][1] == "("+oponent+")":
        for c in range(2):
            for y, x in diagonal_sourad[c]:
                if hraci_pole[y][x] == "()":
                    return x, y

    return None, None
def Obehrani_2(hraci_pole, robot, oponent):
    if hraci_pole[0][0] == "("+oponent+")" and hraci_pole[2][2] == "("+oponent+")":
        for y, x in ((0,1), (1, 0), (1, 2),(2, 1)):
            if hraci_pole[y][x] == "()":
                return x, y
    return None, None
def Utocni_Obehrani_1(hraci_pole, robot, oponent):
    for c in range(2):
        z = 0
        k=0
        for y, x in diagonal_sourad[c]:
            if hraci_pole[y][x] == ("("+robot+")"):
                z = z+1
            if hraci_pole[y][x] == ("("+oponent+")"):
                k=k+1
        if z == 2 and k == 1:
            if c == 1:
                for y, x in diagonal_sourad[0]:
                    if hraci_pole[y][x] == "()":
                        return x, y
                return None, None
            elif c == 0:
                for y, x in diagonal_sourad[1]:
                    if hraci_pole[y][x] == "()":
                        return x, y
                return None, None
    if hraci_pole[1][1] == "("+robot+")":
        for y, x in ((0,1), (1, 0), (1, 2),(2, 1)):
            if hraci_pole[y][x] == "("+oponent+")":
                for c in range(2):
                    for y, x in diagonal_sourad[c]:
                        if hraci_pole[y][x] == "()":
                            return x, y
    return None, None
def Algorytmus(hraci_pole, robot, oponent):
    x=0
    x, y = Doplneni_dvou(hraci_pole, robot, oponent)
    if x == None:
        x, y = Zablokovani_dvou(hraci_pole, robot, oponent)
    if x == None:
        x, y = Obehrani_1(hraci_pole, robot, oponent)
    if x == None:
        x, y = Obehrani_2(hraci_pole, robot, oponent)
    if x == None:
        x, y = Utocni_Obehrani_1(hraci_pole, robot, oponent)
    if x == None:
        x, y = Prostredek(hraci_pole)
    if x == None:
        if not(any("()" in radek for radek in hraci_pole)):
            return None, None
        while True:
            x = random.randint(0,2)
            y = random.randint(0, 2)
            if hraci_pole[y][x] == "()":
                return x, y
    return x, y
