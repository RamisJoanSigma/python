from functools import reduce

def Passar_a_Numero(llista):
    return reduce(lambda a, b: a * 10 + b, llista)

print(Passar_a_Numero([3, 4, 1, 5]))
