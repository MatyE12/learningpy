weaponfactory = int()
barracks = int()
ask = ()
def building(barracks = barracks, weaponfactory = weaponfactory):
    ask = (input("what to build\n" "\tBARRACKS\n" "\tFACTORY\n"))
    if ask == ("barracks").lower():
        barracks += 1
        print("barracks = ",barracks,"factories = ",weaponfactory)
    if ask == ("factory").lower():
        weaponfactory += 1
        print("barracks = ",barracks,"factories = ",weaponfactory)
