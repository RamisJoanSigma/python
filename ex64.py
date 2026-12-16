def concatenar(l1, l2, connector):
    resultat = []
    for a, b in zip(l1, l2):
        resultat.append(a + connector + b)
    return resultat

print(concatenar(["sub", "supra"], ["campio", "campiona"], "-"))
