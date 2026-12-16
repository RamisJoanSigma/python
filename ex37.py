import random
import time

def intro():
    print("""En una epoca on els gegants governen Menorca. Nosaltres necessitem menjar,
    Estem seguint el rastre de l'olor del menjar, pero ens trobem en una cruia.
    Al final de cada cami hi ha un talaiot, en un viuen els gegants bons que ens convidaran
    i en l'altre son uns canibals afamats, i ens menjaran just ens vegin.
    """)

def canviTalaiot():
    talaiot = ""
    while talaiot != "1" and talaiot != "2":
        talaiot = input("A quin Talaiot vols anar? Introdueixi 1 o 2: ")
    return talaiot

def trobada(canviTalaiot):
    print("T'estas apropant al talaiot...")
    time.sleep(2)
    print("Esta fosc i es tenebros...")
    time.sleep(2)
    print("Un gran gegant salta davant teu, t'agafa i ...")
    print("")
    time.sleep(2)
    gegantamic = random.randint(1, 2)
    if canviTalaiot == str(gegantamic):
        print("Et convida a menjar...")
        return True
    else:
        print("Se't menja d'un mos...NAMNAMNAM")
        return False

partidaNova = "si"
punts = 0
while partidaNova == "s" or partidaNova == "si":
    intro()
    nTalaiot = canviTalaiot()
    if trobada(nTalaiot):
        punts = punts + 1
        print("Portes", punts, "punts")
        partidaNova = input("Vols tornar a menjar (jugar)? Introdueixi si o no: ")
    else:
        print("Has perdut! Punts aconseguits:", punts)
        partidaNova = "no"
    print("\n")
print("Final del joc. Punts totals:", punts)
