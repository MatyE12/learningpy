from multiprocessing.resource_sharer import stop

attackedcntry = ()
weaponfactory = int(1)
barracks = int(3)
soldiers = int(1)
weapons = int(1)
techlvl = int(1)
ask = ()
ask2 = ()
power = ()
print("PYCOMMANDER\n" "                    ↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘                 \n" "                  ↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘               \n" "                 ↘↘↘↘↘↘↘                            ↘↘↘↘↘↘               \n" "                 ↘↘↘↘↘↓                              ↘↘↘↘↘               \n" "                 ↘↘↘↘↘                                ↘↘↘↘               \n" "                 ↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘               \n" "                 ↘↘↘↘↘  ↘↘↘↘↘↘↘↘↘↘↘↘↘   ↘↘↘↘↘↘↘↘↘↘↘↘↘ ↘↘↘↘               \n" "                 ↘↘↘↘↘  ↘↘↘↘↘↘↘↘↘↘↘↘↘   ↘↘↘↘↘↘↘↘↘↘↘↘↘ ↘↘↘↘              \n" "                 ↘↘↘↘↘                                ↘↘↘↘               \n" "                 ↘↘↘↘↘  ↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘ ↘↘↘↘               \n" "                 ↘↘↘↘↘                     ↘↘↘↘↘↘↘↘↘↘ ↘↘↘↘               \n" "                 ↘↘↘↘↘                       ↘↘↘↘↘↘↘↘↘↘↘↘↘               \n" "                  ↓↘↘↘↘↘                        ↘↘↘↘↘↘↘↘↘                \n" "                    ↓↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘↘                  \n")

def attack(attackedcntry, power):
    power = (soldiers * techlvl)/1000


def attackstarter():
    global barracks, weaponfactory
    if barracks > 2:
        if soldiers > 0:
            if weaponfactory > 0:
                if weapons >= soldiers:
                    attackedcntry = input("who to attack?\n""USA\n""GERMANY\n""RUSSIA\n""ROMANIA\n")
                    match attackedcntry.lower():


                        case "usa":
                            print("you attacked USA")

                        case "germany":
                            print("you attacked GERMANY")

                        case "russia":
                            print("you attacked RUSSIA")

                        case "romania":
                            print("you attacked ROMANIA")

                        case _:
                            print("wrong country!")

            else:
                print("Build atleast 1 factory with 'build' command")

        else:
            print("Recruit some soldiers with 'recruit' command")

    else:
        print("Build atleast 3 barrack with 'build' command")



def build():
    global barracks, weaponfactory
    ask2 = (input("what to build\n" "\tBARRACKS\n" "\tFACTORY\n"))
    match ask2.lower():
        case "barracks":
            barracks += 1
        case "factory":
            weaponfactory += 1
        case _:
            print("invalid command!")
    print("barracks = ",barracks,"factories = ",weaponfactory)




def game():
    global weaponfactory, barracks

    ask = (input("command?\n" "\tATTACK\n" "\tBUILD\n" "\tRECRUIT\n" "\tEXIT\n"))
    match ask.lower():

        case "attack":
            attackstarter()


        case "build":
            build()

        case "exit":
            return

        case _:
            print("invalid command!")


    game()





game()








