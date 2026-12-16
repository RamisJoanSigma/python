def gran_llista(llista):
    gran = llista[0]
    for n in llista:
        if n > gran:
            gran = n
    return gran

print(gran_llista([3, 4, 2, 3, 10]))
print(gran_llista([-5, -2, -9]))
print(gran_llista([1]))
