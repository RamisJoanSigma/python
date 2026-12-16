import random

codi = []
for i in range(4):
    codi.append(random.randint(0, 9))

intents = 0
while True:
    text = input("Escriu un codi de 4 xifres: ")
    if len(text) != 4 or not text.isdigit():
        print("Ha de ser de 4 xifres")
        continue
    intents = intents + 1
    prova = []
    for c in text:
        prova.append(int(c))

    encertats = 0
    coincideixen = 0
    for i in range(4):
        if prova[i] == codi[i]:
            encertats = encertats + 1
        elif prova[i] in codi:
            coincideixen = coincideixen + 1

    print("Encertats:", encertats, "Coincideixen:", coincideixen)
    if encertats == 4:
        print("Ho has endevinat en", intents, "intents!")
        break
