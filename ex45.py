n = input("Escriu un numero: ")
suma = 0
for c in n:
    suma = suma + int(c)
print("La suma es", suma)
if suma % 2 == 0:
    print("Es parell")
else:
    print("Es senar")
