v = (input("NUMBERS NOW >"))
strnums = []
strnums += v.split(",")
intnums = []
for i in range(len(strnums)):
    intnums.append(int(strnums[i]))

paros = []
paratlan = []
for elem in intnums:

    if elem % 2 == 0:
        paros.append(elem)
    else:
        paratlan.append(elem)

print("párosok",paros,"\n")
print("páratlanok",paratlan)

