import socket
import time
prikaz = ""
konektor = 6767
prikazi = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
fo = "utf-8"
pb = 64
time.sleep(0.5)
prikazi.connect(("192.168.50.227", konektor)) #tady musíte zadat vaše lokální IP (například to co je tam napsané)
while "/quit" not in prikaz: #    while prikaz not in ("exit", "quit"):
    prikaz = input("> ")
    prikazi.send(prikaz.encode(fo))
