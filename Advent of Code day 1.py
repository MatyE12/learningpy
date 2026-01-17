from operator import index

k = 0
lista = []
pointer = 50
s = input("-->")
lista.append(s)
while s != "asd":
    lista.append(s)
    s = input()

def Left(pointer = 50, k = 0):
    if lista[k][0] == "L" :
        str(s)
        s.removeprefix("L")
        pointer -= int[lista[k]]
        k += 1

    elif lista[k][0] == "R" :
        str(s)
        s.removeprefix("R")
        pointer += int[lista[k]]
        k += 1
for s in range(0, len(s)):
    Left(pointer)
