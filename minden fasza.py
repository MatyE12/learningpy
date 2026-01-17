szuldatum = input("Mikor születtél, ebben a formátumban add meg: 2020-12-32\n")
ma = input("Add meg a mai dátumot ugyan ebben a formában!\n")

szuldatum = szuldatum.split("-")
ma = ma.split("-")

for i in range(len(szuldatum)):
    szuldatum[i] = int(szuldatum[i])
    ma[i] = int(ma[i])

honapok = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

napok = 0
while not (szuldatum[0] == ma[0] and szuldatum[1] == ma[1] and szuldatum[2] == ma[2]):

    #szökőév-e
    if szuldatum[1] == 2 and ((szuldatum[1] % 4 == 0 and szuldatum[1] % 100 != 0)
                              or szuldatum[1] % 400 == 0):
        pass
