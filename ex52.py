def crear_llista_fitxer(nom):
    f = open(nom, "r")
    text = f.read()
    f.close()
    return text.split()

print(crear_llista_fitxer("paraules.txt"))
