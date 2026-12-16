n = int(input("Escriu un numero (1 a 900000): "))
while n < 1 or n > 900000:
    n = int(input("Ha d'estar entre 1 i 900000: "))
print("Te", len(str(n)), "digits")
