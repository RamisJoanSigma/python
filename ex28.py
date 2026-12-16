def filtrar_paraules(llista, x):
    nova = []
    for p in llista:
        if len(p) > x:
            nova.append(p)
    return nova

print(filtrar_paraules(["Hola", "Ramis", "IES", "Paraula"], 3))
print(filtrar_paraules(["a", "bb", "ccc"], 1))
