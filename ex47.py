def eliminarcapicua(llista):
    nova = []
    for i in range(1, len(llista) - 1):
        nova.append(llista[i])
    return nova

print(eliminarcapicua([1, 2, 3, 4, 5]))
print(eliminarcapicua(["a", "b", "c"]))
print(eliminarcapicua([1, 2]))
