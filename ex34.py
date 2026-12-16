def nums_que_comencen_per(noms, lletra):
    cont = 0
    for n in noms:
        if n.lower().startswith(lletra.lower()):
            cont = cont + 1
    return cont

lletra = input("Quina lletra? ")
print(nums_que_comencen_per(["Anna", "Pere", "Aina", "Joan", "Pau"], lletra))
