def hi_ha_duplicats(llista):
    for i in range(len(llista)):
        for j in range(i + 1, len(llista)):
            if llista[i] == llista[j]:
                return True
    return False

if __name__ == "__main__":
    print(hi_ha_duplicats([1, 2, 3, 4]))
    print(hi_ha_duplicats([1, 2, 3, 1]))
