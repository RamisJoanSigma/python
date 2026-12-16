def sumar_llista(llista):
    total = 0
    for n in llista:
        total = total + n
    return total

def multiplicar_llista(llista):
    total = 1
    for n in llista:
        total = total * n
    return total

print(sumar_llista([1, 2, 3, 4]))
print(multiplicar_llista([1, 2, 3, 4]))
print(sumar_llista([10, 20]))
print(multiplicar_llista([5, 5]))
