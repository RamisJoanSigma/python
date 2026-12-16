def superposicio(l1, l2):
    for a in l1:
        for b in l2:
            if a == b:
                return True
    return False

print(superposicio([1, 2, 3], [4, 5, 3]))
print(superposicio([1, 2, 3], [4, 5, 6]))
print(superposicio(["a", "b"], ["c", "b"]))
