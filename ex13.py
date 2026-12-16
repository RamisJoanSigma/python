while True:
    print("1 sumar")
    print("2 restar")
    print("3 multiplicar")
    print("4 dividir")
    print("5 potencia")
    print("6 sortir")
    op = input("Opcio: ")
    if op == "6":
        break
    a = float(input("Primer numero: "))
    b = float(input("Segon numero: "))
    if op == "1":
        print(a + b)
    elif op == "2":
        print(a - b)
    elif op == "3":
        print(a * b)
    elif op == "4":
        if b == 0:
            print("No es pot dividir per zero")
        else:
            print(a / b)
    elif op == "5":
        print(a ** b)
    else:
        print("Opcio no valida")
