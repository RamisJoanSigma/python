def gran_de_tres(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

print(gran_de_tres(1, 2, 3))
print(gran_de_tres(9, 2, 3))
print(gran_de_tres(4, 10, 3))
print(gran_de_tres(5, 5, 5))
