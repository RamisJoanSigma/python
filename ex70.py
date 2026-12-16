def dividir(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Atencio, vols dividir per zero!")
        return None

print(dividir(10, 2))
print(dividir(5, 0))
