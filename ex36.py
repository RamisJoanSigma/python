def es_de_traspas(any):
    if any % 4 == 0 and any % 100 != 0:
        return True
    elif any % 400 == 0:
        return True
    else:
        return False

n = int(input("Escriu un any: "))
if es_de_traspas(n):
    print("Es de traspas")
else:
    print("No es de traspas")
