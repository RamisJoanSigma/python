def esta_ordenada(llista):
    asc = True
    desc = True
    for i in range(len(llista) - 1):
        if llista[i] > llista[i + 1]:
            asc = False
        if llista[i] < llista[i + 1]:
            desc = False
    if asc:
        return "esta ordenada de forma ascendent"
    elif desc:
        return "esta ordenada de forma descendent"
    else:
        return "no esta ordenada"

print(esta_ordenada([3, 2, 1]))
print(esta_ordenada([4, 5, 6]))
print(esta_ordenada([4, 1, 6]))
