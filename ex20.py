def invertir(cadena):
    resultat = ""
    for c in cadena:
        resultat = c + resultat
    return resultat

print(invertir("Soc del Ramis"))
print(invertir("hola"))
print(invertir("python"))
