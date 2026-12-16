def coincidencies(llista):
    cont = 0
    for i, valor in enumerate(llista):
        if i == valor:
            cont = cont + 1
    return cont

print(coincidencies([0, 2, 3, 3, 4]))
