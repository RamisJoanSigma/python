binari = input("Escriu un numero binari: ")
numero = 0
for c in binari:
    numero = numero * 2 + int(c)
print("En decimal es", numero)
