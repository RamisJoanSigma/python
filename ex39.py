p1 = input("Primera paraula: ")
p2 = input("Segona paraula: ")

if p1[-3:] == p2[-3:]:
    print("Rimen")
elif p1[-2:] == p2[-2:]:
    print("Rimen un poc")
else:
    print("No rimen")
