n = int(input("Numero (1 a 20): "))
while n < 1 or n > 20:
    n = int(input("Ha d'estar entre 1 i 20: "))
for i in range(1, 11):
    print(n, "x", i, "=", n * i)
