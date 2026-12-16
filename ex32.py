def mostrar_majors_que(tupla, x):
    for n in tupla:
        if n > x:
            print(n)

llista = []
for i in range(5):
    llista.append(int(input("Escriu un numero: ")))
tupla = tuple(llista)
mostrar_majors_que(tupla, 18)
