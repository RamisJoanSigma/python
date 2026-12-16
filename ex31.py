any_actual = int(input("Any actual: "))
noms = []
anys = []
for i in range(4):
    noms.append(input("Nom: "))
    anys.append(int(input("Any de naixement: ")))

print("Any actual", any_actual)
print("Nom\t\tData naixement\tAnys que fara aquest any")
for i in range(4):
    print(noms[i] + "\t\t" + str(anys[i]) + "\t\t" + str(any_actual - anys[i]))
