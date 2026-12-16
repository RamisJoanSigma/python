from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, especie, edat):
        self.especie = especie
        self.edat = edat

    @abstractmethod
    def xerrar(self):
        pass

    @abstractmethod
    def mourem(self):
        pass

    def quisoc(self):
        print("Soc un", self.especie, "i tinc", self.edat, "anys")

class Cavall(Animal):
    def __init__(self, edat):
        Animal.__init__(self, "cavall", edat)

    def xerrar(self):
        print("Iiiiiih")

    def mourem(self):
        print("Galopo")

class Dofi(Animal):
    def __init__(self, edat):
        Animal.__init__(self, "dofi", edat)

    def xerrar(self):
        print("Iiiik iik")

    def mourem(self):
        print("Neu")

class Abella(Animal):
    def __init__(self, edat):
        Animal.__init__(self, "abella", edat)

    def xerrar(self):
        print("Bzzzz")

    def mourem(self):
        print("Vol")

    def picar(self):
        print("Pica!")

class Huma(Animal):
    def __init__(self, nom, edat):
        Animal.__init__(self, "huma", edat)
        self.nom = nom

    def xerrar(self):
        print("Hola, em dic", self.nom)

    def mourem(self):
        print("Camino")

class Fiet(Huma):
    def __init__(self, nom, edat, pares):
        Huma.__init__(self, nom, edat)
        self.pares = pares

    def nompares(self):
        for p in self.pares:
            print(p.nom)

class Centaure(Cavall, Huma):
    def __init__(self, nom, edat):
        Animal.__init__(self, "centaure", edat)
        self.nom = nom

    def xerrar(self):
        print("Hola, soc el centaure", self.nom)

    def mourem(self):
        print("Galopo amb dues mans")

class Xou:
    def xerrar(self):
        print("Benvinguts al xou!")

    def mourem(self):
        print("Ballem!")

    def quisoc(self):
        print("Soc un xou")

pare = Huma("Joan", 40)
mare = Huma("Maria", 38)
fill = Fiet("Pau", 5, [pare, mare])
fill.nompares()

llista = [Cavall(5), Dofi(8), Abella(1), pare, fill, Centaure("Quiro", 100), Xou()]
for a in llista:
    a.quisoc()
    a.xerrar()
    a.mourem()
    print()

Abella(2).picar()
