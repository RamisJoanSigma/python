n = int(input("Escriu un numero menor de 100: "))
while n >= 100:
    n = int(input("Ha de ser menor de 100: "))

suma = 0
i = n - 4
while i > 0:
    suma = suma + i ** 2
    i = i - 4
print(suma)
