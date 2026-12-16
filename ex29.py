def comptar_majuscules(cadena):
    cont = 0
    for c in cadena:
        if c.isupper():
            cont = cont + 1
    return cont

print(comptar_majuscules("Hola Em dic Pere"))
print(comptar_majuscules("tot en minuscules"))
print(comptar_majuscules("TOT"))
