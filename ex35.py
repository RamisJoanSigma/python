def comptar_vocals(paraula):
    a = 0
    e = 0
    i = 0
    o = 0
    u = 0
    for c in paraula.lower():
        if c == "a":
            a = a + 1
        elif c == "e":
            e = e + 1
        elif c == "i":
            i = i + 1
        elif c == "o":
            o = o + 1
        elif c == "u":
            u = u + 1
    print("Hi ha", a, "a's,", e, "e's,", i, "i's,", o, "o's i", u, "u's")

comptar_vocals("Ratapinyada")
comptar_vocals("Menorca")
