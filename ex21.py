def es_palindrom(paraula):
    if paraula == paraula[::-1]:
        return True
    else:
        return False

for p in ["radar", "ara", "civic", "rallar", "tapat", "simis", "refer", "casa", "hola"]:
    print(p, es_palindrom(p))
