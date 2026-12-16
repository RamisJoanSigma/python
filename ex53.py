def index_paraula(llista, paraula):
    for i in range(len(llista)):
        if llista[i] == paraula:
            return i
    return -1

l = ["amunt", "baix", "casa", "dia"]
print(index_paraula(l, "casa"))
print(index_paraula(l, "pau"))
