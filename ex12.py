def major_edat(edat):
    if edat > 18:
        return "Es major d'edat"
    elif edat == 18:
        return "Te exactament 18 anys"
    else:
        return "No es major d'edat"

if __name__ == "__main__":
    edat = int(input("Quina edat tens? "))
    print(major_edat(edat))
