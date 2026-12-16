capital = float(input("Capital (entre 50000 i 800000): "))
while capital < 50000 or capital > 800000:
    capital = float(input("Torna-ho a provar (entre 50000 i 800000): "))

interes = float(input("Interes (entre 0.5 i 13): "))
while interes < 0.5 or interes > 13:
    interes = float(input("Torna-ho a provar (entre 0.5 i 13): "))

anys = int(input("Anys (entre 3 i 40): "))
while anys < 3 or anys > 40:
    anys = int(input("Torna-ho a provar (entre 3 i 40): "))

final = capital * (1 + interes / 100) ** anys
print("Capital final:", round(final, 2))
