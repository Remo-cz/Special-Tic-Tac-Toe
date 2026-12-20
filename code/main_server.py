import socket
import threading
import time
import json

fo = "utf-8" #formát
pb = 1024 #pocet_bitů
konektor = 6767
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("0.0.0.0", konektor))
server.listen()
seznam_pc = {}
cislo_jmena = 0
globals()

robots_wins = 0
oponent_wins = 0
pocet_remiz = 0


class Pc:
    def __init__(self, cislo_pc, klient, klientIP):
        self.cislo_pc = cislo_pc
        self.klient = klient
        self.klientIp = klientIP
def vyhlaseni_jmena(kolik):
    global cislo_jmena
    jmena = []
    for x in range(kolik):
        cislo_jmena += 1
        jmena.insert(x, ("Remo" + str(cislo_jmena)))
    return jmena

def komunikace_s_klientem(klient, klientIP, cislopc):
    global robots_wins, oponent_wins, pocet_remiz
    print("konekce:", end=": ")
    print(klientIP, klient)
    while True:
        zprava = klient.recv(pb).decode(fo)
        time.sleep(0.1)
        if zprava == "":
            pass
        elif zprava[0] == "/":

            if any(("pc"+(str(c))) in zprava for c in seznam_pc.keys()):
                for c in  seznam_pc.keys():
                    if ("pc"+(str(c))) in zprava:
                        prijemce = seznam_pc[c].klient
                        prijemce.send(zprava.encode(fo))

            elif "/start" in zprava:
                for x in range(10, 0, -1):
                    print(f"zahajuji finální sekvenci za:{x}")
                    time.sleep(1)
                print()
                print()
                print("ZAHAJUJI FINÁLNÍ SEKVENCI")
                print()
                print()
                for c in seznam_pc.keys():
                    prijemce = seznam_pc[c].klient
                    prijemce.send(zprava.encode(fo))
            else:
                for c in seznam_pc.keys():
                    prijemce = seznam_pc[c].klient
                    prijemce.send(zprava.encode(fo))
        elif "@" in zprava:
            if "vyhrál" in zprava:
                robots_wins = robots_wins +1
                print(f"robots wins = {robots_wins}")
            elif "prohrál" in zprava:
                oponent_wins = oponent_wins +1
                print(f"oponents wins = {oponent_wins}")
            elif "remizoval" in zprava:
                pocet_remiz = pocet_remiz + 1
                print(f"pocet remiz = {pocet_remiz}")
            #dál předat přímo klientovi zprávu
        elif zprava[0] == "#":
            klient.send((json.dumps(vyhlaseni_jmena(int(zprava[2:])))).encode(fo))
        else:
            print(f"{cislopc}PC píše: {zprava}")
def prijimani_klientu():
    cislopc = -1
    print("server připraven!")
    while True:
        klient, klientIP = server.accept()
        print(f"někdo se napojil: {klient}")
        poc = Pc(cislopc, klient, klientIP)
        seznam_pc[cislopc] = poc
        threading.Thread(target=komunikace_s_klientem, args=(klient, klientIP, cislopc)).start()
        cislopc = cislopc +1


program = threading.Thread(target=prijimani_klientu)
program.start()
