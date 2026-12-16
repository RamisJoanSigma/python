import os

if not os.path.exists("Prova"):
    os.mkdir("Prova")
os.chdir("Prova")

f = open("Ex12.txt", "w")
f.write("Anna\nPere\nJoan\nMaria\n")
f.close()

f = open("Ex12.txt", "a")
f.write("Professor1\nProfessora2\n")
f.close()

f = open("Ex12.txt", "r")
noms = f.read().split()
f.close()
print(noms)
