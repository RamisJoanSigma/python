def elimina_duplicats(llista):
    nova = []
    for n in llista:
        if n not in nova:
            nova.append(n)
    return nova

print(elimina_duplicats([1, 2, 2, 3, 1, 4]))
print(elimina_duplicats(["a", "b", "a"]))
