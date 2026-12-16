while True:
    print("1 sumar")
    print("2 restar")
    print("3 multiplicar")
    print("4 dividir")
    print("5 decimal a binari")
    print("6 decimal a octal")
    print("7 decimal a hexadecimal")
    print("8 binari a decimal")
    print("9 octal a decimal")
    print("10 hexadecimal a decimal")
    print("0 sortir")
    op = input("Opcio: ")
    if op == "0":
        break
    if op in ["1", "2", "3", "4"]:
        a = float(input("Primer numero: "))
        b = float(input("Segon numero: "))
        if op == "1":
            print(a + b)
        elif op == "2":
            print(a - b)
        elif op == "3":
            print(a * b)
        else:
            if b == 0:
                print("No es pot dividir per zero")
            else:
                print(a / b)
    elif op == "5":
        n = int(input("Numero: "))
        print(bin(n))
    elif op == "6":
        n = int(input("Numero: "))
        print(oct(n))
    elif op == "7":
        n = int(input("Numero: "))
        print(hex(n))
    elif op == "8":
        n = input("Numero binari: ")
        print(int(n, 2))
    elif op == "9":
        n = input("Numero octal: ")
        print(int(n, 8))
    elif op == "10":
        n = input("Numero hexadecimal: ")
        print(int(n, 16))
    else:
        print("Opcio no valida")
