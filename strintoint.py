from PIL.ImImagePlugin import split

v = (input("NUMBERS NOW >"))
strnums = []
strnums += v.split(",")
intnums = []
for i in range(len(strnums)):
    intnums.append(int(strnums[i]))
print(intnums)