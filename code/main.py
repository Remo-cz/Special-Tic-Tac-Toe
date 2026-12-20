import random
import socket
import time
import threading

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import json
from Algoritmus import Algorytmus



boti = {}


fo = "utf-8" #formát
pb = 1024 #pocet_bitů
konektor = 6767
ukoly = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
time.sleep(0.5)

zadana_ip = input("zadej ip: ")
ukoly.connect((zadana_ip, konektor)) #tady možná budeme muset změnit IP
i = ""
pocet_kopii = int(input("zadejte počet kopií"))

zprava_o_poctu_kopii = "# "+(str(pocet_kopii))
print(pocet_kopii)
ukoly.send(zprava_o_poctu_kopii.encode(fo))

json_text = ukoly.recv(1024).decode()
prijata_jmena = json.loads(json_text)

while i != "/start":
    i = ukoly.recv(pb).decode(fo)
def vyhlaseni_jmena():
    global cislo_jmena
    if cislo_jmena < 20:
        cislo_jmena += 1
    jmeno = "karel" + str(cislo_jmena)
    return jmeno


def hned_po_hre_dalsi(prohl):
    tlacitko = WebDriverWait(prohl, 9.9).until(
        EC.element_to_be_clickable((By.XPATH, "//button[.//span[contains(text(),'Play again')]]"))
    )
    print(tlacitko.text)
    tlacitko.click()
    WebDriverWait(prohl, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "#tic-tac-toe .s-3x3"))
    )


def hrat_ne_primo(prohl):
    WebDriverWait(prohl, 15).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "button.btn.btn-light"))
    ).click()
    kliknuti_na_hrat_z_hlavniho_menu(prohl)


def dalsi_hra(prohl):
    try:
        try:
            hned_po_hre_dalsi(prohl)
        except Exception:
            hrat_ne_primo(prohl)
    except Exception:
        #prohlížež jde na webouvou stránku: ("https://papergames.io/en/tic-tac-toe#google_vignette")
        kliknuti_na_hrat_z_hlavniho_menu(prohl)


def kliknuti_na_policko(prohl, iks, ypsilon):
    mrizka = WebDriverWait(prohl, 20).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "#tic-tac-toe .s-3x3"))
    )
    policko = mrizka.find_element(By.CLASS_NAME, "cell-" + str(ypsilon) + "-" + str(iks))
    time.sleep(0.1)
    policko.click()


def rozpoznani_kroku_oponenta(prohl, oponent, hraci_pole, rada_prazdnych):
    print(oponent)
    mrizka = WebDriverWait(prohl, 20).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "#tic-tac-toe .s-3x3"))
    )
    c = 0
    while c <= 40:
        for y in rada_prazdnych:
            for x in y:
                if isinstance(x, tuple):
                    vec = mrizka.find_element(By.CLASS_NAME, "cell-" + str(x[0]) + "-" + str(x[1]))
                    prazdnota = vec.find_elements(By.XPATH, "./*")
                    if prazdnota:
                        print("prazdnota nalezena")
                        return (x[1], x[0])

        print("cekam " + str(c), end=", ")
        time.sleep(1)
        c += 1


def rozdeleni_hracu(prohl, robot):
    hrac = WebDriverWait(prohl, 40).until(
        EC.presence_of_element_located((By.CLASS_NAME, "players-container"))
    )

    text = hrac.find_element(By.CLASS_NAME, "text-truncate").text
    krizek = hrac.find_elements(By.CLASS_NAME, "cross-light")

    if robot == text:
        if krizek:
            return "X"
        else:
            return "O"
    else:
        if krizek:
            return "O"
        else:
            print("krizek neni u protivnika")
            return "X"


def Kdo_ma_prvni_tah(prohl, robot, jmeno):
    print("KDO MÁ PRVNÍ TAH?:")
    profilovky = WebDriverWait(prohl, 40).until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, ".align-items-center .ng-star-inserted .app-user-avatar .img-wrapper"))
    )
    for profil in profilovky:
        hrac = profil.find_element(By.XPATH, "./../../preceding-sibling::*[1]/*[1]")
        if hrac.text == jmeno:
            kruh = profil.find_elements(By.XPATH, "./following-sibling::*[1]")
            if kruh:
                return True
    return False


def kliknuti_na_hrat_z_hlavniho_menu(prohl):
    tlacitko_hrat = WebDriverWait(prohl, 30).until(
        EC.presence_of_all_elements_located((By.CLASS_NAME, "btn-secondary"))
    )
    tlacitko_hrat[0].click()


def oznam_vyhry(vyherce, hraci_pole):
    for t in hraci_pole:
        print(t)
    print("vyhral: " + vyherce)
    return vyherce


def remiza(hraci_pole):
    for t in hraci_pole:
        print(t)
    return True


def kontrola_vyhry(hrac, hraci_pole, diagonal_sourad):
    for y in range(3):
        if hraci_pole[y].count("(" + hrac + ")") == 3:
            return oznam_vyhry(hrac, hraci_pole)
    for x in range(3):
        z = 0
        for y in range(3):
            if hraci_pole[y][x] == "(" + hrac + ")":
                z += 1
        if z == 3:
            return oznam_vyhry(hrac, hraci_pole)
    for c in range(2):
        z = 0
        for y, x in diagonal_sourad[c]:
            if hraci_pole[y][x] == ("(" + hrac + ")"):
                z += 1
        if z == 3:
            return oznam_vyhry(hrac, hraci_pole)
    if not (any("()" in radek for radek in hraci_pole)):
        return remiza(hraci_pole)


def Pridavani_veci(hrac, x, y, rada_prazdnych, hraci_pole, diagonal_sourad):
    if x is not None:
        hraci_pole[y][x] = "(" + hrac + ")"
        rada_prazdnych[y][x] = False
        print(rada_prazdnych)

        for t in hraci_pole:
            print(t)
        vyhra = kontrola_vyhry(hrac, hraci_pole, diagonal_sourad)
    else:
        vyhra = kontrola_vyhry(hrac, hraci_pole, diagonal_sourad)
    if vyhra:
        return vyhra


def Robot_Krok(prohl, hraci_pole, robot, oponent, rada_prazdnych, diagonal_sourad):
    iks, ypsilon = Algorytmus(hraci_pole, robot, oponent)
    kliknuti_na_policko(prohl, iks, ypsilon)
    vyhra = Pridavani_veci(robot, iks, ypsilon, rada_prazdnych, hraci_pole, diagonal_sourad)
    if vyhra:
        return vyhra


def Oponenta_krok(prohl, oponent, hraci_pole, rada_prazdnych, diagonal_sourad):
    iks  =  int(input("Zadejte číslo vašeho sloupce"))
    ypsilon,  =  int(input("Zadejte šíslo vašeho řádku "))#rozpoznani_kroku_oponenta(prohl, oponent, hraci_pole, rada_prazdnych)
    vyhra = Pridavani_veci(oponent, iks, ypsilon, rada_prazdnych, hraci_pole, diagonal_sourad)
    if vyhra:
        return vyhra


def main_program(bot):
    jmeno = bot.jmeno
    print(jmeno)
    prohl = webdriver.Chrome()
    while True:
        prohl.get("https://youtu.be/dQw4w9WgXcQ#google_vignette")
        print("nějká neznámá chyba, pokud ji neumíš opravit, tak vypadni!!!")
    prohl.get("https://papergames.io/en/tic-tac-toe#google_vignette")
    # tohle je na souhlasi cookise musíte to tam nechat, ale nedávno to tlačítko celé přepracovali, že už nebude fungovat a musíte si to najít ručně.

    print("Zahájeno hraní! " + jmeno)

    kliknuti_na_hrat_z_hlavniho_menu(prohl)

    print(jmeno)
    kolonka_jmena = WebDriverWait(prohl, 40).until(
        EC.presence_of_element_located((By.CLASS_NAME, "input-xl"))
    )
    kolonka_jmena.click()
    kolonka_jmena.send_keys(jmeno)
    kolonka_jmena.submit()


    while bot.pauza:
        diagonal_sourad = [
            [(0, 0), (1, 1), (2, 2)],
            [(2, 0), (1, 1), (0, 2)]
        ]
        hraci_pole = [["()", "()", "()"],
                      ["()", "()", "()"],
                      ["()", "()", "()"]]
        print(hraci_pole)
        rada_prazdnych = []
        for r in range(3):
            rada_prazdnych.append([])
            for s in range(3):
                rada_prazdnych[r].append((r, s))
        print(rada_prazdnych)
        prvni_tah = ""

        try:
            robot = rozdeleni_hracu(prohl, jmeno)
            if robot == "X":
                oponent = "O"
            else:
                oponent = "X"

            if Kdo_ma_prvni_tah(prohl, robot, jmeno):
                print("první tah má robot")
                prvni_tah = jmeno
            else:
                print("protivník má první tah")

            vyhra = None
            while True:
                if prvni_tah == jmeno:
                    vyhra = Robot_Krok(prohl, hraci_pole, robot, oponent, rada_prazdnych, diagonal_sourad)
                    if vyhra:
                        break
                    vyhra = Oponenta_krok(prohl, oponent, hraci_pole, rada_prazdnych, diagonal_sourad)
                    if vyhra:
                        break
                else:
                    vyhra = Oponenta_krok(prohl, oponent, hraci_pole, rada_prazdnych, diagonal_sourad)
                    if vyhra:
                        break
                    vyhra = Robot_Krok(prohl, hraci_pole, robot, oponent, rada_prazdnych, diagonal_sourad)
                    if vyhra:
                        break
        except Exception:
            prohl.get("https://papergames.io/en/tic-tac-toe#google_vignette")
            kliknuti_na_hrat_z_hlavniho_menu(prohl)
        else:
            if vyhra == robot:
                message = f"{jmeno} vyhrál @"
            elif vyhra == oponent:
                message = f"{jmeno} prohrál @"
            elif vyhra is True:
                message = f"{jmeno} remizoval @"
            poslani_zpravy(message)
            dalsi_hra(prohl)

        time.sleep(1)
    prohl.get("https://papergames.io/en/tic-tac-toe")
def poslani_zpravy(message):
    ukoly.send(message.encode(fo))

class Bot:
    def __init__(self, jmeno):
        self.jmeno = jmeno
        self.pauza = True


print(prijata_jmena)
for x in range(pocet_kopii):
    jmeno = prijata_jmena[x]
    bot = Bot(jmeno)
    boti[jmeno] = bot
    print(x)
    program = threading.Thread(target=main_program, args=(bot,), daemon=True)
    program.start()

try:
    while "/all exit2" not in i and "/exit2 all" not in i:
        i = ukoly.recv(pb).decode(fo)
        print(i)
        if (any((klic) in i for klic in boti)or "all" in i) and "exit" in i:
            for klic in boti:
                if klic in i:
                    if "exit" in i:
                        bot = boti[klic]
                        bot.pauza = False
                elif "all" in i:
                    for klic in boti:
                        bot = boti[klic]
                        bot.pauza = False
        time.sleep(1)
except Exception:
    pass

try:
    import os
    os.system("taskkill /F /IM chromedriver.exe /T")
    os.system("taskkill /F /IM chrome.exe /T")
except Exception:
    pass
