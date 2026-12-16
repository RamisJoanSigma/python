import random
from ex49 import hi_ha_duplicats

def llista_20_elements():
    llista = []
    for i in range(20):
        llista.append(random.randint(1, 100))
    return llista

l = llista_20_elements()
print(l)
if hi_ha_duplicats(l):
    print("Hi ha duplicats")
else:
    print("No hi ha duplicats")
