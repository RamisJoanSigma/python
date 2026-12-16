a = int(input("Primer numero: "))
b = int(input("Segon numero: "))
if a > b:
    a, b = b, a
suma = 0
for i in range(a, b + 1):
    suma = suma + i
print("La suma es", suma)
