def llegir_fitxer(nom):
    try:
        f = open(nom, "r")
        text = f.read()
        f.close()
        return text
    except FileNotFoundError:
        print("El fitxer no existeix")
    except:
        print("Hi ha hagut un problema obrint el fitxer")

def llegir_fitxer_with(nom):
    try:
        with open(nom, "r") as f:
            return f.read()
    except FileNotFoundError:
        print("El fitxer no existeix")
    except:
        print("Hi ha hagut un problema obrint el fitxer")

print(llegir_fitxer("paraules.txt"))
print(llegir_fitxer_with("paraules.txt"))
print(llegir_fitxer("noexisteix.txt"))
