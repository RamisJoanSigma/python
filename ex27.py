def paraula_mes_llarga(llista):
    llarga = llista[0]
    for p in llista:
        if len(p) > len(llarga):
            llarga = p
    return llarga

print(paraula_mes_llarga(["Hola", "Ramis", "IES", "Paraula"]))
print(paraula_mes_llarga(["a", "bb", "ccc"]))
