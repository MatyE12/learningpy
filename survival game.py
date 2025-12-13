import random

print("Üdvözöllek a zombi támadás 2000 játékában! (100% veszélyes)\n\n")
input("-- start --")

backpack = ["Konzerv", "Víz", "Kötszer", "Elemlámpa", "Fegyver"]
seged = ["Konzerv", "Víz"]


num_of_days = 0
while len(backpack) > 0:
    chance = random.randrange(1, 11)

    if chance <= 3:
        #kapunk valamit
        backpack.append(seged[random.randrange(0,1)])
        print("Szerencséd van, kaptál egy ", backpack[len(backpack)-1], "-t!")

    elif chance <= 8:
        # nyugodt nap
        if "Konzerv" in backpack:
            print("Nyugodt napod van, elfogyott egy konzerv.")
            backpack.remove("Konzerv")
        elif "Víz" in backpack:
            print("Nyugodt napod van, elfogyott egy víz.")
            backpack.remove("Víz")
        else:
            index = random.randrange(0, len(backpack)-1)
            print("Nyugodt napod van, elfogyott egy", backpack[index])
            backpack.remove(backpack[index])
    else:
        print("Megtámadtak! Elvesztek ezek a tárgyak: ")
        for i in range(2):
            if len(backpack) > 0:
                index = random.randrange(0, len(backpack)-1)
                print(backpack[index])
                backpack.remove(backpack[index])

    print("Hátizsák tartalma: ",backpack)
    input("-- következő nap")
    num_of_days += 1

print("Meghaltál, ennyi napig éltél túl: ", num_of_days)