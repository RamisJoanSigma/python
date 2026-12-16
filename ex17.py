def longitud(x):
    cont = 0
    for i in x:
        cont = cont + 1
    return cont

print(longitud([1, 2, 3, 4]))
print(longitud("hola"))
print(longitud(""))
print(longitud(["a", "b"]))
