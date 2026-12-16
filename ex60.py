cont = 0
for n in range(2, 101):
    primer = True
    for i in range(2, n):
        if n % i == 0:
            primer = False
    if primer:
        print(n)
        cont = cont + 1
print("Hi ha", cont, "numeros primers")
