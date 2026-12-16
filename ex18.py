def es_vocal(c):
    if c.lower() in "aeiou":
        return True
    else:
        return False

print(es_vocal("a"))
print(es_vocal("E"))
print(es_vocal("b"))
print(es_vocal("z"))
