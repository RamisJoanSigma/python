def fer_diccionari(llista):
    d = {}
    for i, valor in enumerate(llista):
        d[valor] = i
    return d

print(fer_diccionari(("casa", "cotxe", "cadira", "taula")))
